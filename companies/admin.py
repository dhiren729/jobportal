from django.contrib import admin

from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = (
        "company_name",
        "owner",
        "is_approved",
        "industry",
        "city",
        "country",
    )

    search_fields = (
        "company_name",
        "city",
    )

    list_filter = (
        "is_approved",
        "industry",
        "country",
    )

    actions = ("approve_companies",)

    @admin.action(description="Approve selected companies")
    def approve_companies(self, request, queryset):
        queryset.update(is_approved=True)
