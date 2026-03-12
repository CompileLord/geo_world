from django.db.models import Sum, Count, Q
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiParameter
from django.utils.translation import activate
from worldscoup.utils import LanguageMixin, language_param

from .models import Country
from .serializers import CountryListSerializer, CountryDetailSerializer, ContinentSerializer
from .utils import get_localized_continent






class CountryListView(LanguageMixin, generics.ListAPIView):
    """
    GET /api/v1/countries/
    List all countries with pagination and optional filtering.
    """
    serializer_class = CountryListSerializer

    @extend_schema(
        parameters=[
            OpenApiParameter(name='continent', description='Filter by continent code (e.g. EU, AS)', type=str),
            OpenApiParameter(name='q', description='Search by country name', type=str),
            OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str),
            OpenApiParameter(name='page_size', description='Number of items per page', type=int),
        ],
        summary='List all countries',
        description='Returns a paginated list of all countries. Supports filtering by continent, searching by name, and language localization.',
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def get_queryset(self):
        queryset = Country.objects.all()
        continent = self.request.query_params.get('continent')
        search = self.request.query_params.get('q')

        if continent:
            queryset = queryset.filter(continent=continent.upper())
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) | 
                Q(name_en__icontains=search) | 
                Q(name_ru__icontains=search) | 
                Q(name_tg__icontains=search)
            )

        return queryset


class CountryDetailView(LanguageMixin, generics.RetrieveAPIView):
    """
    GET /api/v1/countries/{id}/
    Retrieve a single country by ID.
    """
    queryset = Country.objects.all()
    serializer_class = CountryDetailSerializer

    @extend_schema(
        parameters=[
            OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str),
        ],
        summary='Get country details',
        description='Returns full details of a country by its ID. Supports language localization.'
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)


@extend_schema(
    parameters=[
        OpenApiParameter(name='q', description='Search query', type=str, required=True),
        OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str),
    ],
    responses=CountryListSerializer(many=True),
    summary='Search countries',
    description='Search countries by name (case-insensitive partial match). Supports language localization.',
)
@api_view(['GET'])
@language_param
def country_search(request):
    """GET /api/v1/countries/search/?q={name}"""
    query = request.query_params.get('q', '')
    if not query:
        return Response({'error': 'Query parameter "q" is required.'}, status=status.HTTP_400_BAD_REQUEST)

    countries = Country.objects.filter(
        Q(name__icontains=query) | 
        Q(name_en__icontains=query) | 
        Q(name_ru__icontains=query) | 
        Q(name_tg__icontains=query)
    )
    serializer = CountryListSerializer(countries, many=True)
    return Response(serializer.data)


@extend_schema(
    parameters=[
        OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str),
    ],
    responses=CountryListSerializer(many=True),
    summary='Countries by continent',
    description='Returns all countries belonging to a specific continent. Supports language localization.',
)
@api_view(['GET'])
@language_param
def countries_by_continent(request, continent_name):
    """GET /api/v1/countries/continent/{name}/"""
    # Map full name to code
    continent_map = {
        'africa': 'AF', 'asia': 'AS', 'europe': 'EU',
        'north-america': 'NA', 'south-america': 'SA',
        'oceania': 'OC', 'antarctica': 'AN',
        'af': 'AF', 'as': 'AS', 'eu': 'EU',
        'na': 'NA', 'sa': 'SA', 'oc': 'OC', 'an': 'AN',
    }
    code = continent_map.get(continent_name.lower())
    if not code:
        return Response(
            {'error': f'Unknown continent: {continent_name}. Use codes: AF, AS, EU, NA, SA, OC, AN'},
            status=status.HTTP_404_NOT_FOUND
        )

    countries = Country.objects.filter(continent=code)
    serializer = CountryListSerializer(countries, many=True)
    return Response(serializer.data)


@extend_schema(
    parameters=[
        OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str),
    ],
    responses=CountryListSerializer(many=True),
    summary='Top 10 countries by area',
)
@api_view(['GET'])
@language_param
def top_by_area(request):
    """GET /api/v1/countries/top/area/"""
    countries = Country.objects.order_by('-area')[:10]
    serializer = CountryListSerializer(countries, many=True)
    return Response(serializer.data)


@extend_schema(
    parameters=[
        OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str),
    ],
    responses=CountryListSerializer(many=True),
    summary='Top 10 countries by population',
)
@api_view(['GET'])
@language_param
def top_by_population(request):
    """GET /api/v1/countries/top/population/"""
    countries = Country.objects.order_by('-population')[:10]
    serializer = CountryListSerializer(countries, many=True)
    return Response(serializer.data)


@extend_schema(
    parameters=[
        OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str),
    ],
    responses=CountryListSerializer(many=True),
    summary='Top 10 countries by GDP',
)
@api_view(['GET'])
@language_param
def top_by_gdp(request):
    """GET /api/v1/countries/top/gdp/"""
    countries = Country.objects.filter(gdp__isnull=False).order_by('-gdp')[:10]
    serializer = CountryListSerializer(countries, many=True)
    return Response(serializer.data)


@extend_schema(
    parameters=[
        OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str),
    ],
    responses=CountryDetailSerializer,
    summary='Get a random country',
)
@api_view(['GET'])
@language_param
def random_country(request):
    """GET /api/v1/countries/random/"""
    country = Country.objects.order_by('?').first()
    if not country:
        return Response({'error': 'No countries found.'}, status=status.HTTP_404_NOT_FOUND)
    serializer = CountryDetailSerializer(country)
    return Response(serializer.data)


@extend_schema(
    parameters=[
        OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str),
    ],
    responses=ContinentSerializer(many=True),
    summary='List all continents',
    description='Returns aggregated data for all continents with country counts and totals.',
)
@api_view(['GET'])
@language_param
def continent_list(request):
    """GET /api/v1/continents/"""
    continents_data = []
    lang = request.GET.get('language', 'en')
    for code, name in Country.CONTINENTS:
        countries = Country.objects.filter(continent=code)
        agg = countries.aggregate(
            total_population=Sum('population'),
            total_area=Sum('area'),
            country_count=Count('id'),
        )
        if agg['country_count'] > 0:
            continents_data.append({
                'code': code,
                'name': get_localized_continent(code, lang),
                'country_count': agg['country_count'],
                'total_population': agg['total_population'] or 0,
                'total_area': agg['total_area'] or 0,
            })
    return Response(continents_data)


@extend_schema(
    parameters=[
        OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str),
    ],
    responses=ContinentSerializer,
    summary='Get continent details',
    description='Returns continent data with full list of countries.',
)
@api_view(['GET'])
@language_param
def continent_detail(request, continent_name):
    """GET /api/v1/continents/{name}/"""
    continent_map = {
        'africa': 'AF', 'asia': 'AS', 'europe': 'EU',
        'north-america': 'NA', 'south-america': 'SA',
        'oceania': 'OC', 'antarctica': 'AN',
        'af': 'AF', 'as': 'AS', 'eu': 'EU',
        'na': 'NA', 'sa': 'SA', 'oc': 'OC', 'an': 'AN',
    }
    code = continent_map.get(continent_name.lower())
    if not code:
        return Response(
            {'error': f'Unknown continent: {continent_name}'},
            status=status.HTTP_404_NOT_FOUND
        )

    lang = request.GET.get('language', 'en')
    display_name = get_localized_continent(code, lang)
    countries = Country.objects.filter(continent=code)
    agg = countries.aggregate(
        total_population=Sum('population'),
        total_area=Sum('area'),
        country_count=Count('id'),
    )

    data = {
        'code': code,
        'name': display_name,
        'country_count': agg['country_count'],
        'total_population': agg['total_population'] or 0,
        'total_area': agg['total_area'] or 0,
        'countries': CountryListSerializer(countries, many=True).data,
    }
    return Response(data)
