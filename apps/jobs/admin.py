from django.contrib import admin
from .models import WebJob


@admin.register(WebJob)
class WebJobAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'company',
        'location',
        'job_type',
        'is_active'
    )

    list_filter = (
        'job_type',
        'is_active'
    )

    search_fields = (
        'title',
        'location',
        'company__company_name'
    )