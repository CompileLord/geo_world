import os
import sys
import django

# Add project root to sys.path
sys.path.append(os.getcwd())

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'worldscoup.settings')
django.setup()

from django.conf import settings
settings.ALLOWED_HOSTS.append('testserver')

from rest_framework.test import APIRequestFactory
from apps.countries.views import CountryListView, CountryDetailView
from apps.countries.models import Country

def verify_localization():
    print("Initializing verification...")
    factory = APIRequestFactory()
    
    # 1. Test CountryListView with search and language=tg
    request = factory.get('/api/v1/countries/', {'q': 'Tajikistan', 'language': 'tg'})
    view = CountryListView.as_view()
    response = view(request)
    
    print("\n--- Testing CountryListView?q=Tajikistan&language=tg ---")
    if response.status_code == 200:
        tj = next((c for c in response.data['results'] if c['slug'] == 'tajikistan'), None)
        if tj:
            print(f"Name (tg): {tj['name']}")
        else:
            print("Tajikistan not found in search results.")
    else:
        print(f"Error: {response.status_code}")

    # 2. Test CountryDetailView with language=ru
    tj_obj = Country.objects.filter(slug='tajikistan').first()
    if tj_obj:
        request = factory.get(f'/api/v1/countries/{tj_obj.id}/', {'language': 'ru'})
        view = CountryDetailView.as_view()
        response = view(request, pk=tj_obj.id)
        
        print("\n--- Testing CountryDetailView/{id}?language=ru ---")
        if response.status_code == 200:
            print(f"Name (ru): {response.data['name']}")
            print(f"Capital (ru): {response.data['capital']}")
        else:
            print(f"Error: {response.status_code}")
    
    # 3. Test country_search with language=tg
    from apps.countries.views import country_search
    request = factory.get('/api/v1/countries/search/', {'q': 'Tajikistan', 'language': 'tg'})
    response = country_search(request)
    print("\n--- Testing country_search?q=Tajikistan&language=tg ---")
    if response.status_code == 200:
        if response.data:
            print(f"Search Result Name (tg): {response.data[0]['name']}")
        else:
            print("No search results found.")
    else:
        print(f"Error: {response.status_code}")

    # 4. Test continent_list with language=ru
    from apps.countries.views import continent_list
    request = factory.get('/api/v1/continents/', {'language': 'ru'})
    response = continent_list(request)
    print("\n--- Testing continent_list?language=ru ---")
    if response.status_code == 200:
        asia = next((c for c in response.data if c['code'] == 'AS'), None)
        if asia:
            print(f"Continent Name (ru): {asia['name']}")
    else:
        print(f"Error: {response.status_code}")

if __name__ == "__main__":
    verify_localization()
