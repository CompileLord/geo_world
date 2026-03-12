from django.contrib import admin
from .models import Quiz


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['question_text_short', 'question_type', 'difficulty', 'country', 'correct_answer', 'is_active', 'created_at']
    list_filter = ['question_type', 'difficulty', 'is_active', 'country']
    search_fields = ['question_text', 'correct_answer', 'option_1', 'option_2', 'option_3', 'option_4']
    list_editable = ['is_active']
    ordering = ['-created_at']
    list_per_page = 25

    fieldsets = (
        ('Question', {
            'fields': ('question_type', 'question_text', 'image', 'country', 'difficulty', 'is_active')
        }),
        ('Answer Options', {
            'fields': ('correct_answer', 'option_1', 'option_2', 'option_3', 'option_4'),
            'description': 'The correct_answer must match one of the 4 options exactly.'
        }),
    )

    def question_text_short(self, obj):
        """Truncated question text for list display."""
        return obj.question_text[:80] + ('...' if len(obj.question_text) > 80 else '')
    question_text_short.short_description = 'Question'
