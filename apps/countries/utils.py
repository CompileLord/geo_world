from .models import Country

def get_localized_continent(code, lang):
    """Helper to manually localize continent names."""
    continent_map = {
        'en': {
            'AF': 'Africa', 'AS': 'Asia', 'EU': 'Europe',
            'NA': 'North America', 'SA': 'South America',
            'OC': 'Oceania', 'AN': 'Antarctica'
        },
        'ru': {
            'AF': 'Африка', 'AS': 'Азия', 'EU': 'Европа',
            'NA': 'Северная Америка', 'SA': 'Южная Америка',
            'OC': 'Океания', 'AN': 'Антарктида'
        },
        'tg': {
            'AF': 'Африка', 'AS': 'Осиё', 'EU': 'Аврупо',
            'NA': 'Америкаи Шимолӣ', 'SA': 'Америкаи Ҷанубӣ',
            'OC': 'Уқёнусия', 'AN': 'Антарктида'
        }
    }
    lang_map = continent_map.get(lang, continent_map['en'])
    return lang_map.get(code, dict(Country.CONTINENTS).get(code))
