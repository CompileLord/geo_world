from django.urls import path
from . import views

urlpatterns = [
    path('random/', views.quiz_random, name='quiz-random'),
    path('check/', views.quiz_check, name='quiz-check'),
    path('types/', views.quiz_types, name='quiz-types'),
]
