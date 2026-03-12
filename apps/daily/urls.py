from django.urls import path
from . import views

urlpatterns = [
    path('country-of-day/', views.country_of_day, name='country-of-day'),
    path('country-of-day/history/', views.country_of_day_history, name='country-of-day-history'),
    path('photo-of-day/', views.photo_of_day, name='photo-of-day'),
    path('photo-of-day/history/', views.photo_of_day_history, name='photo-of-day-history'),
]
