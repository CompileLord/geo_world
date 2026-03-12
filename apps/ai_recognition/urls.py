from django.urls import path
from . import views

urlpatterns = [
    path('recognize/', views.ai_recognize, name='ai-recognize'),
    path('results/', views.AIResultListView.as_view(), name='ai-results-list'),
    path('results/<int:pk>/', views.AIResultDetailView.as_view(), name='ai-result-detail'),
]
