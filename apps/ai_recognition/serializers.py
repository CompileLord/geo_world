from rest_framework import serializers
from .models import AIResult


class AIRecognizeRequestSerializer(serializers.Serializer):
    """Serializer for the AI recognition request (image upload)."""
    image = serializers.ImageField()
    auto_translate = serializers.BooleanField(default=False, required=False)



class AIResultSerializer(serializers.ModelSerializer):
    """Serializer for AI recognition results."""

    class Meta:
        model = AIResult
        fields = ['id', 'image', 'predicted_country', 'confidence', 'raw_response', 'created_at', 'ip_address']
        read_only_fields = ['id', 'predicted_country', 'confidence', 'raw_response', 'created_at', 'ip_address']


class AIResultListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for listing AI results."""

    class Meta:
        model = AIResult
        fields = ['id', 'predicted_country', 'confidence', 'created_at']
