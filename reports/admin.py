from django.contrib import admin
from .models import Report


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('report_id', 'market_name', 'created_at')
    search_fields = ('report_id', 'market_name')
    list_filter = ('created_at',)
    readonly_fields = ('report_id', 'created_at')
    ordering = ('-created_at',)
