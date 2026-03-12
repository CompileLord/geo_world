from django.urls import path
from . import views

urlpatterns = [
    # Countries
    path('', views.CountryListView.as_view(), name='country-list'),
    path('search/', views.country_search, name='country-search'),
    path('random/', views.random_country, name='country-random'),
    path('top/area/', views.top_by_area, name='country-top-area'),
    path('top/population/', views.top_by_population, name='country-top-population'),
    path('top/gdp/', views.top_by_gdp, name='country-top-gdp'),
    path('continent/<str:continent_name>/', views.countries_by_continent, name='countries-by-continent'),
    path('<int:pk>/', views.CountryDetailView.as_view(), name='country-detail'),
]
