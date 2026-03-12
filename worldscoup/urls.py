"""
WorldScoup URL Configuration.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from apps.countries.views import continent_list, continent_detail

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # API v1
    path('api/v1/countries/', include('apps.countries.urls')),
    path('api/v1/continents/', continent_list, name='continent-list'),
    path('api/v1/continents/<str:continent_name>/', continent_detail, name='continent-detail'),
    path('api/v1/', include('apps.daily.urls')),
    path('api/v1/quiz/', include('apps.quiz.urls')),
    path('api/v1/ai/', include('apps.ai_recognition.urls')),

    # OpenAPI / Swagger
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
