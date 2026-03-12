from django.contrib import admin
from .models import AIResult


@admin.register(AIResult)
class AIResultAdmin(admin.ModelAdmin):
    list_display = ['predicted_country', 'confidence_pct', 'ip_address', 'created_at']
    list_filter = ['created_at', 'predicted_country']
    search_fields = ['predicted_country', 'raw_response']
    ordering = ['-created_at']
    readonly_fields = ['image', 'predicted_country', 'confidence', 'raw_response', 'created_at', 'ip_address']
    list_per_page = 25

    @admin.display(description='Confidence')
    def confidence_pct(self, obj):
        return f'{obj.confidence:.0%}'

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return True  # Allow cleanup
