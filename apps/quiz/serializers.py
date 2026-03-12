import random
from rest_framework import serializers
from .models import Quiz


class QuizSerializer(serializers.ModelSerializer):
    """Serializer for quiz questions with shuffled answer options."""
    options = serializers.SerializerMethodField()
    country_name = serializers.CharField(source='country.name', read_only=True, default=None)

    class Meta:
        model = Quiz
        fields = [
            'id', 'question_type', 'image', 'question_text',
            'options', 'country_name', 'difficulty',
        ]

    def get_options(self, obj):
        """Return shuffled answer options."""
        options = [obj.option_1, obj.option_2, obj.option_3, obj.option_4]
        random.shuffle(options)
        return options


class QuizCheckSerializer(serializers.Serializer):
    """Serializer for checking a quiz answer."""
    question_id = serializers.IntegerField()
    answer = serializers.CharField(max_length=200)


class QuizResultSerializer(serializers.Serializer):
    """Serializer for quiz check result."""
    correct = serializers.BooleanField()
    correct_answer = serializers.CharField()
    explanation = serializers.CharField(required=False, allow_blank=True)


class QuizTypeSerializer(serializers.Serializer):
    """Serializer for listing quiz question types."""
    type_code = serializers.CharField()
    type_name = serializers.CharField()
    count = serializers.IntegerField()
