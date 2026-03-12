"""
Comprehensive test script for Geography App queries.
Run via: python manage.py shell < scripts/test_queries.py
"""

import json
from django.db.models import Q, Count, Avg, Max
from django.utils.translation import activate
from apps.countries.models import Country
from apps.daily.models import PhotoOfDay, CountryOfDay
from apps.quiz.models import Quiz

def print_section(title):
    print(f"\n{'='*20} {title} {'='*20}")

def print_country(c):
    print(f"- {c.name} ({c.continent}) | Capital: {c.capital} | Pop: {c.population:,}")

# 1. Basic Listing
print_section("1. ALL COUNTRIES")
all_countries = Country.objects.all()
print(f"Total countries found: {all_countries.count()}")
for c in all_countries[:5]:
    print_country(c)

# 2. Filtering by Continent
print_section("2. FILTER BY CONTINENT (Asia)")
asia_countries = Country.objects.filter(continent='AS')
print(f"Countries in Asia: {asia_countries.count()}")
for c in asia_countries[:3]:
    print_country(c)

# 3. Complex Filtering
print_section("3. LARGE POPULATION IN EUROPE (>50M)")
large_eu = Country.objects.filter(continent='EU', population__gt=50000000)
for c in large_eu:
    print_country(c)

# 4. Searching
print_section("4. SEARCHING 'stan' OR 'Moscow'")
search_results = Country.objects.filter(Q(name__icontains='stan') | Q(capital__icontains='Moscow'))
for c in search_results:
    print_country(c)

# 5. Translation Queries (Using modeltranslation)
print_section("5. TRANSLATION TEST")

def test_language(lang_code):
    print(f"\n--- Testing Language: {lang_code} ---")
    activate(lang_code)
    # Important: accessing translated fields requires the translated name or generic field
    tajikistan = Country.objects.filter(name_en='Tajikistan').first()
    if tajikistan:
        # Re-fetch or refresh to ensure translated fields are populated correctly in the current session
        tajikistan = Country.objects.get(pk=tajikistan.pk)
        print(f"Name ({lang_code}): {tajikistan.name}")
        print(f"Capital ({lang_code}): {tajikistan.capital}")
        print(f"Government ({lang_code}): {tajikistan.government_type}")
    else:
        print("Tajikistan not found in DB!")

test_language('en')
test_language('ru')
test_language('tg')
activate('en') # Reset

# 6. Relationship Queries (Reverse Lookups)
print_section("6. RELATIONSHIP QUERIES (Quiz questions per Country)")
countries_with_quiz_count = Country.objects.annotate(num_quizzes=Count('quiz_questions'))
for c in countries_with_quiz_count.filter(num_quizzes__gt=0):
    print(f"- {c.name}: {c.num_quizzes} questions")

# 7. Aggregations
print_section("7. AGGREGATIONS")
stats = Country.objects.aggregate(
    avg_pop=Avg('population'),
    max_area=Max('area'),
    count=Count('id')
)
print(f"Average Population: {stats['avg_pop']:,.0f}")
print(f"Largest Area: {stats['max_area']:,} km²")
print(f"Total Countries in DB: {stats['count']}")

# 8. Daily Features Lookups
print_section("8. DAILY FEATURES")
active_photo = PhotoOfDay.objects.filter(is_active=True).first()
if active_photo:
    print(f"Active Photo: {active_photo.title} ({active_photo.country.name})")

active_country = CountryOfDay.objects.filter(is_active=True).first()
if active_country:
    print(f"Active Country of the Day: {active_country.country.name}")
    print(f"Fun Fact: {active_country.fun_fact}")

# 9. JSON Data Check
print_section("9. LANGUAGES FORMAT CHECK")
tj = Country.objects.filter(name_en='Tajikistan').first()
if tj:
    try:
        langs = json.loads(tj.languages)
        print(f"Tajikistan Languages (JSON): {', '.join(langs)}")
    except:
        print(f"Tajikistan Languages (Raw): {tj.languages}")

print_section("TESTING COMPLETE")
