from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Country


@admin.register(Country)
class CountryAdmin(TranslationAdmin):
    list_display = ['name', 'capital', 'continent', 'population', 'area', 'gdp', 'currency']
    list_filter = ['continent']
    search_fields = ['name', 'capital', 'currency', 'nationality']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['name']
    list_per_page = 30

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'capital', 'continent', 'largest_city', 'nationality')
        }),
        ('Statistics', {
            'fields': ('population', 'area', 'gdp')
        }),
        ('Details', {
            'fields': ('currency', 'languages', 'religion', 'time_zone', 'calling_code')
        }),
        ('Government', {
            'fields': ('government_type', 'president')
        }),
        ('Content', {
            'fields': ('history', 'description'),
            'classes': ('collapse',),
        }),
        ('Media', {
            'fields': ('flag', 'image')
        }),
    )
