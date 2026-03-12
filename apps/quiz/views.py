import random
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiParameter

from .models import Quiz
from .serializers import QuizSerializer, QuizCheckSerializer, QuizResultSerializer, QuizTypeSerializer


@extend_schema(
    parameters=[
        OpenApiParameter(name='count', description='Number of random questions (default: 1)', type=int),
        OpenApiParameter(name='type', description='Filter by question type (flag, capital, photo, currency, population)', type=str),
        OpenApiParameter(name='difficulty', description='Filter by difficulty (easy, medium, hard)', type=str),
    ],
    responses=QuizSerializer(many=True),
    summary='Get random quiz questions',
    description='Returns random quiz questions with shuffled answer options.',
)
@api_view(['GET'])
def quiz_random(request):
    """GET /api/v1/quiz/random/"""
    count = int(request.query_params.get('count', 1))
    question_type = request.query_params.get('type')
    difficulty = request.query_params.get('difficulty')

    queryset = Quiz.objects.filter(is_active=True)

    if question_type:
        queryset = queryset.filter(question_type=question_type)
    if difficulty:
        queryset = queryset.filter(difficulty=difficulty)

    # Get random questions
    total = queryset.count()
    if total == 0:
        return Response(
            {'message': 'No quiz questions available.'},
            status=status.HTTP_404_NOT_FOUND
        )

    count = min(count, total)
    questions = random.sample(list(queryset), count)

    serializer = QuizSerializer(questions, many=True)
    return Response(serializer.data)


@extend_schema(
    request=QuizCheckSerializer,
    responses=QuizResultSerializer,
    summary='Check quiz answer',
    description='Check if the submitted answer is correct. Returns correctness and the correct answer.',
)
@api_view(['POST'])
def quiz_check(request):
    """POST /api/v1/quiz/check/"""
    serializer = QuizCheckSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    question_id = serializer.validated_data['question_id']
    answer = serializer.validated_data['answer']

    try:
        question = Quiz.objects.get(pk=question_id, is_active=True)
    except Quiz.DoesNotExist:
        return Response(
            {'error': 'Question not found.'},
            status=status.HTTP_404_NOT_FOUND
        )

    is_correct = answer.strip().lower() == question.correct_answer.strip().lower()

    result = {
        'correct': is_correct,
        'correct_answer': question.correct_answer,
        'explanation': f'{question.correct_answer} is the correct answer for: {question.question_text}',
    }

    return Response(result)


@extend_schema(
    responses=QuizTypeSerializer(many=True),
    summary='List quiz question types',
    description='Returns all available question types with counts of active questions.',
)
@api_view(['GET'])
def quiz_types(request):
    """GET /api/v1/quiz/types/"""
    types_data = []
    for code, name in Quiz.QUESTION_TYPES:
        count = Quiz.objects.filter(question_type=code, is_active=True).count()
        types_data.append({
            'type_code': code,
            'type_name': name,
            'count': count,
        })
    return Response(types_data)
