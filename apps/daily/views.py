from datetime import date
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiParameter
from worldscoup.utils import language_param

from .models import PhotoOfDay, CountryOfDay
from .serializers import (
    PhotoOfDaySerializer, PhotoOfDayListSerializer,
    CountryOfDaySerializer, CountryOfDayListSerializer,
)


@extend_schema(
    responses=CountryOfDaySerializer,
    summary='Get Country of the Day',
    description='Returns the current country of the day. Falls back to the latest available if none is set for today.',
    parameters=[OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str)],
)
@api_view(['GET'])
@language_param
def country_of_day(request):
    """GET /api/v1/country-of-day/"""
    # Try to get today's active record
    today = date.today()
    cod = CountryOfDay.objects.filter(is_active=True).first()

    if not cod:
        # Fall back to today's date
        cod = CountryOfDay.objects.filter(date=today).first()

    if not cod:
        # Fall back to the latest available
        cod = CountryOfDay.objects.filter(date__lte=today).first()

    if not cod:
        return Response(
            {'message': 'No country of the day available.'},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = CountryOfDaySerializer(cod)
    return Response(serializer.data)


@extend_schema(
    responses=CountryOfDayListSerializer(many=True),
    summary='Country of the Day history',
    description='Returns the history of all previous countries of the day.',
    parameters=[OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str)],
)
@api_view(['GET'])
@language_param
def country_of_day_history(request):
    """GET /api/v1/country-of-day/history/"""
    entries = CountryOfDay.objects.all()[:30]
    serializer = CountryOfDayListSerializer(entries, many=True)
    return Response(serializer.data)


@extend_schema(
    responses=PhotoOfDaySerializer,
    summary='Get Photo of the Day',
    description='Returns the current photo of the day (is_active=True).',
    parameters=[OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str)],
)
@api_view(['GET'])
@language_param
def photo_of_day(request):
    """GET /api/v1/photo-of-day/"""
    pod = PhotoOfDay.objects.filter(is_active=True).first()

    if not pod:
        # Fall back to latest
        pod = PhotoOfDay.objects.first()

    if not pod:
        return Response(
            {'message': 'No photo of the day available.'},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = PhotoOfDaySerializer(pod)
    return Response(serializer.data)


@extend_schema(
    responses=PhotoOfDayListSerializer(many=True),
    summary='Photo of the Day history',
    description='Returns the history of all previous photos of the day.',
    parameters=[OpenApiParameter(name='language', description='Language code (en, ru, tg)', type=str)],
)
@api_view(['GET'])
@language_param
def photo_of_day_history(request):
    """GET /api/v1/photo-of-day/history/"""
    entries = PhotoOfDay.objects.all()[:30]
    serializer = PhotoOfDayListSerializer(entries, many=True)
    return Response(serializer.data)
