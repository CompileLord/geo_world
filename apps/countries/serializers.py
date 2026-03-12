from rest_framework import serializers
from .models import Country
from .utils import get_localized_continent


class CountryListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for listing countries."""
    continent_display = serializers.SerializerMethodField()

    class Meta:
        model = Country
        fields = [
            'id', 'name', 'capital', 'continent', 'continent_display',
            'population', 'area', 'flag', 'image', 'slug',
        ]

    def get_continent_display(self, obj):
        request = self.context.get('request')
        lang = 'en'
        if request:
            lang = request.GET.get('language', 'en')
        return get_localized_continent(obj.continent, lang)


class CountryDetailSerializer(serializers.ModelSerializer):
    """Full detail serializer for a single country."""
    continent_display = serializers.SerializerMethodField()
    languages = serializers.SerializerMethodField()

    class Meta:
        model = Country
        fields = '__all__'

    def get_continent_display(self, obj):
        request = self.context.get('request')
        lang = 'en'
        if request:
            lang = request.GET.get('language', 'en')
        return get_localized_continent(obj.continent, lang)

    def get_languages(self, obj):
        """Parse languages field — supports comma-separated or JSON list."""
        if not obj.languages:
            return []
        # Try JSON first
        import json
        try:
            return json.loads(obj.languages)
        except (json.JSONDecodeError, TypeError):
            # Fall back to comma-separated
            return [lang.strip() for lang in obj.languages.split(',') if lang.strip()]


class ContinentSerializer(serializers.Serializer):
    """Serializer for aggregated continent data."""
    code = serializers.CharField()
    name = serializers.CharField()
    country_count = serializers.IntegerField()
    total_population = serializers.IntegerField()
    total_area = serializers.FloatField()
    countries = CountryListSerializer(many=True, required=False)
