from django.contrib import admin
from .models import WebPackage


@admin.register(WebPackage)
class WebPackageAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'price',
        'duration_days',
        'job_limit',
        'is_active'
    )

    list_filter = (
        'is_active',
    )

    search_fields = (
        'name',
    )