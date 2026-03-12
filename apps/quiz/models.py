from django.db import models
from apps.countries.models import Country


class Quiz(models.Model):
    """Quiz question with 4 answer options."""

    QUESTION_TYPES = [
        ('flag', 'Угадай страну по флагу'),
        ('capital', 'Назови столицу'),
        ('photo', 'Угадай страну по фото'),
        ('currency', 'Назови валюту'),
        ('population', 'Определи по населению'),
    ]

    DIFFICULTY_LEVELS = [
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard'),
    ]

    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES)
    image = models.ImageField(upload_to='quiz/images/', blank=True, null=True, help_text='Image (flag, photo)')
    question_text = models.CharField(max_length=500)
    correct_answer = models.CharField(max_length=200)
    option_1 = models.CharField(max_length=200)
    option_2 = models.CharField(max_length=200)
    option_3 = models.CharField(max_length=200)
    option_4 = models.CharField(max_length=200)
    country = models.ForeignKey(Country, on_delete=models.SET_NULL, blank=True, null=True, related_name='quiz_questions')
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_LEVELS, default='medium')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Quiz Question'
        verbose_name_plural = 'Quiz Questions'
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.question_type}] {self.question_text[:60]}"
