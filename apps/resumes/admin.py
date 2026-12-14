from django.contrib import admin
from .models import WebResume


@admin.register(WebResume)
class WebResumeAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'candidate',
        'is_default',
        'uploaded_at'
    )

    list_filter = (
        'is_default',
    )

    search_fields = (
        'title',
        'candidate__username'
    )