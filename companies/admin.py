from django.contrib import admin

from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = (
        "company_name",
        "industry",
        "city",
        "country",
    )

    search_fields = (
        "company_name",
        "city",
    )

    list_filter = (
        "industry",
        "country",
    )