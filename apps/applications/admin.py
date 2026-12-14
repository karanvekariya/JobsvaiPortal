from django.contrib import admin
from .models import WebApplication


@admin.register(WebApplication)
class WebApplicationAdmin(admin.ModelAdmin):

    list_display = (
        'candidate',
        'job',
        'status',
        'applied_at'
    )

    list_filter = (
        'status',
        'applied_at'
    )

    search_fields = (
        'candidate__username',
        'job__title'
    )