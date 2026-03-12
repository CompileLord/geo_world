from rest_framework import serializers
from .models import PhotoOfDay, CountryOfDay
from apps.countries.serializers import CountryListSerializer


class PhotoOfDaySerializer(serializers.ModelSerializer):
    """Serializer for Photo of the Day."""
    country = CountryListSerializer(read_only=True)

    class Meta:
        model = PhotoOfDay
        fields = ['id', 'title', 'location', 'country', 'image', 'description', 'date', 'is_active']


class PhotoOfDayListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for Photo of the Day history."""
    country_name = serializers.CharField(source='country.name', read_only=True)

    class Meta:
        model = PhotoOfDay
        fields = ['id', 'title', 'location', 'country_name', 'image', 'date']


class CountryOfDaySerializer(serializers.ModelSerializer):
    """Serializer for Country of the Day."""
    country = CountryListSerializer(read_only=True)

    class Meta:
        model = CountryOfDay
        fields = ['id', 'country', 'fun_fact', 'image', 'date', 'is_active']


class CountryOfDayListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for Country of the Day history."""
    country_name = serializers.CharField(source='country.name', read_only=True)

    class Meta:
        model = CountryOfDay
        fields = ['id', 'country_name', 'fun_fact', 'date']
