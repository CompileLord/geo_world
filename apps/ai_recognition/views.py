from rest_framework import generics, status
from rest_framework.decorators import api_view, throttle_classes, parser_classes
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.parsers import MultiPartParser
from drf_spectacular.utils import extend_schema

from .models import AIResult
from .serializers import AIRecognizeRequestSerializer, AIResultSerializer, AIResultListSerializer
from .services import recognize_country_from_image, get_client_ip, translate_text


class AIRecognizeThrottle(AnonRateThrottle):
    """Custom throttle for AI recognition: 10 requests/hour."""
    rate = '10/hour'


from rest_framework.parsers import MultiPartParser, FormParser


@extend_schema(
    request={
        'multipart/form-data': {
            'type': 'object',
            'properties': {
                'image': {
                    'type': 'string',
                    'format': 'binary'
                }
            },
            'required': ['image']
        }
    },
    responses=AIResultSerializer,
    summary='Recognize country from image',
    description='Upload an image and the AI will predict which country it represents. Max file size: 5MB. Supported formats: JPEG, PNG, WEBP.',
)
@api_view(['POST'])
@throttle_classes([AIRecognizeThrottle])
@parser_classes([MultiPartParser, FormParser])
def ai_recognize(request):
    """POST /api/v1/ai/recognize/"""
    serializer = AIRecognizeRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    image = serializer.validated_data['image']

    # Validate file type
    allowed_types = ['image/jpeg', 'image/png', 'image/webp']
    if image.content_type not in allowed_types:
        return Response(
            {'error': f'Unsupported file type: {image.content_type}. Allowed: JPEG, PNG, WEBP.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Validate file size (5MB)
    if image.size > 5 * 1024 * 1024:
        return Response(
            {'error': 'Image too large. Maximum size is 5MB.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        result = recognize_country_from_image(image)
    except ValueError as e:
        return Response({'error': str(e)}, status=status.HTTP_503_SERVICE_UNAVAILABLE)
    except Exception as e:
        return Response(
            {'error': 'AI service temporarily unavailable. Please try again later.'},
            status=status.HTTP_503_SERVICE_UNAVAILABLE
        )

    # Find the corresponding country in the DB
    from apps.countries.models import Country
    from apps.countries.serializers import CountryDetailSerializer
    from django.db.models import Q
    from django.utils import translation

    predicted_name = result.get('country', 'Unknown')
    country_obj = Country.objects.filter(Q(name__iexact=predicted_name)).first()

    # Get language from URL/request
    user_lang = getattr(request, 'LANGUAGE_CODE', 'en')
    
    # AI response fields
    predicted_country = result.get('country', 'Unknown')
    explanation = result.get('explanation', '')

    # Auto Translation using Gemini 2.0 Flash
    if serializer.validated_data.get('auto_translate'):
        if user_lang != 'en':
            predicted_country = translate_text(predicted_country, user_lang)
            explanation = translate_text(explanation, user_lang)

    # Save result
    ai_result = AIResult.objects.create(
        image=image,
        predicted_country=predicted_country,
        confidence=result.get('confidence', 0.0),
        raw_response=result.get('raw_response', ''),
        ip_address=get_client_ip(request),
    )

    response_data = {
        'id': ai_result.id,
        'predicted_country': ai_result.predicted_country,
        'confidence': ai_result.confidence,
        'description': explanation,
        'created_at': ai_result.created_at,
    }

    if country_obj:
        # Serializer will use user_lang via modeltranslation
        with translation.override(user_lang):
            response_data['country_data'] = CountryDetailSerializer(country_obj, context={'request': request}).data
    else:
        response_data['country_data'] = None

    return Response(response_data, status=status.HTTP_201_CREATED)


class AIResultListView(generics.ListAPIView):
    """GET /api/v1/ai/results/ — History of all AI recognitions."""
    queryset = AIResult.objects.all()
    serializer_class = AIResultListSerializer
    pagination_class = None

    @extend_schema(summary='AI recognition history', description='Returns the history of all AI recognition attempts.')
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)


class AIResultDetailView(generics.RetrieveAPIView):
    """GET /api/v1/ai/results/{id}/ — Specific AI recognition result."""
    queryset = AIResult.objects.all()
    serializer_class = AIResultSerializer

    @extend_schema(summary='Get AI recognition result', description='Returns the details of a specific AI recognition result.')
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)
