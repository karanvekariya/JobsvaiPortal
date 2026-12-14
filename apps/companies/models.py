from django.db import models
from django.conf import settings


class WebCompany(models.Model):

    owner = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='company'
    )

    company_name = models.CharField(max_length=200)

    email = models.EmailField()

    phone = models.CharField(max_length=15, blank=True)

    website = models.URLField(blank=True)

    description = models.TextField(blank=True)

    address = models.TextField(blank=True)

    city = models.CharField(max_length=100)

    country = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.company_name

    class Meta:
        db_table = 'web_companies'