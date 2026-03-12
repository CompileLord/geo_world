from modeltranslation.translator import register, TranslationOptions
from .models import PhotoOfDay, CountryOfDay

@register(PhotoOfDay)
class PhotoOfDayTranslationOptions(TranslationOptions):
    fields = ('title', 'location', 'description')

@register(CountryOfDay)
class CountryOfDayTranslationOptions(TranslationOptions):
    fields = ('fun_fact',)
