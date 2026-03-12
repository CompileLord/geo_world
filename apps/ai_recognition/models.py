from django.db import models


class AIResult(models.Model):
    """Stores results from AI country recognition via Gemini."""

    image = models.ImageField(upload_to='ai/uploads/')
    predicted_country = models.CharField(max_length=100)
    confidence = models.FloatField(help_text='Confidence score 0.0 to 1.0')
    raw_response = models.TextField(help_text='Full Gemini API response')
    created_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)

    class Meta:
        verbose_name = 'AI Recognition Result'
        verbose_name_plural = 'AI Recognition Results'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.predicted_country} ({self.confidence:.0%}) - {self.created_at}"
