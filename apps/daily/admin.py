from django.contrib import admin
from .models import PhotoOfDay, CountryOfDay


@admin.register(PhotoOfDay)
class PhotoOfDayAdmin(admin.ModelAdmin):
    list_display = ['title', 'location', 'country', 'date', 'is_active']
    list_filter = ['is_active', 'date', 'country']
    search_fields = ['title', 'location', 'description']
    list_editable = ['is_active']
    ordering = ['-date']


@admin.register(CountryOfDay)
class CountryOfDayAdmin(admin.ModelAdmin):
    list_display = ['country', 'date', 'is_active']
    list_filter = ['is_active', 'date']
    search_fields = ['country__name', 'fun_fact']
    list_editable = ['is_active']
    ordering = ['-date']
