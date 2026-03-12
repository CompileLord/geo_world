from modeltranslation.translator import register, TranslationOptions
from .models import Country

@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = (
        'name', 'capital', 'currency', 'languages', 'religion',
        'nationality', 'government_type', 'president',
        'largest_city', 'history', 'description'
    )
