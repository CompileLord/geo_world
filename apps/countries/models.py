from django.db import models
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _


class Country(models.Model):
    """Model representing a country with comprehensive geographic and political data."""

    CONTINENTS = [
        ('AF', _('Africa')),
        ('AS', _('Asia')),
        ('EU', _('Europe')),
        ('NA', _('North America')),
        ('SA', _('South America')),
        ('OC', _('Oceania')),
        ('AN', _('Antarctica')),
    ]

    name = models.CharField(max_length=100, unique=True, db_index=True)
    capital = models.CharField(max_length=100)
    continent = models.CharField(max_length=2, choices=CONTINENTS, db_index=True)
    population = models.BigIntegerField(db_index=True)
    area = models.FloatField(help_text='Area in km²')
    gdp = models.FloatField(null=True, blank=True, help_text='GDP in billion USD')
    currency = models.CharField(max_length=100)
    languages = models.TextField(help_text='Languages (comma-separated or JSON)')
    religion = models.CharField(max_length=200, blank=True, null=True)
    time_zone = models.CharField(max_length=100)
    calling_code = models.CharField(max_length=20, help_text='e.g. +992')
    nationality = models.CharField(max_length=100)
    government_type = models.CharField(max_length=100, blank=True, null=True)
    president = models.CharField(max_length=200, blank=True, null=True, help_text='President / Leader')
    largest_city = models.CharField(max_length=100, blank=True, null=True)
    history = models.TextField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    flag = models.ImageField(upload_to='photos/flags/', blank=True, null=True, help_text='Flag image file')
    image = models.ImageField(upload_to='photos/countries/', blank=True, null=True, help_text='Country photo file')
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        verbose_name = 'Country'
        verbose_name_plural = 'Countries'
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
