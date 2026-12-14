from django.contrib import admin
from .models import WebCompany


@admin.register(WebCompany)
class WebCompanyAdmin(admin.ModelAdmin):

    list_display = (
        'company_name',
        'email',
        'city',
        'country'
    )

    search_fields = (
        'company_name',
        'email',
        'city'
    )