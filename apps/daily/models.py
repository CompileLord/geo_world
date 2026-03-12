from django.db import models
from apps.countries.models import Country


class PhotoOfDay(models.Model):
    """Photo of the day — a daily featured photo from a country."""

    title = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='photos_of_day')
    image = models.ImageField(upload_to='photos/daily/', help_text='Featured photo file')
    description = models.TextField()
    date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=False, help_text='Current photo of the day')

    class Meta:
        verbose_name = 'Photo of the Day'
        verbose_name_plural = 'Photos of the Day'
        ordering = ['-date']

    def __str__(self):
        return f"{self.title} ({self.date})"

    def save(self, *args, **kwargs):
        # Ensure only one active photo of the day
        if self.is_active:
            PhotoOfDay.objects.filter(is_active=True).exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)


class CountryOfDay(models.Model):
    """Country of the day — a daily featured country."""

    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='country_of_days')
    fun_fact = models.TextField()
    image = models.ImageField(upload_to='photos/daily/', blank=True, null=True, help_text='Country photo file')
    date = models.DateField(unique=True)
    is_active = models.BooleanField(default=False, help_text='Currently active country of the day')

    class Meta:
        verbose_name = 'Country of the Day'
        verbose_name_plural = 'Countries of the Day'
        ordering = ['-date']

    def __str__(self):
        return f"{self.country.name} ({self.date})"

    def save(self, *args, **kwargs):
        # Ensure only one active country of the day
        if self.is_active:
            CountryOfDay.objects.filter(is_active=True).exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)
