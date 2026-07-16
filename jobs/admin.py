from django.contrib import admin

from .models import Category, Skill, Job


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    prepopulated_fields = {
        "slug": ("name",)
    }


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "company",
        "category",
        "job_type",
        "work_mode",
        "is_approved",
        "is_active",
        "deadline",
    )

    list_filter = (
        "job_type",
        "work_mode",
        "is_approved",
        "is_active",
        "category",
    )

    search_fields = (
        "title",
        "company__company_name",
    )

    filter_horizontal = (
        "skills",
    )

    actions = ("approve_jobs",)

    @admin.action(description="Approve and publish selected jobs")
    def approve_jobs(self, request, queryset):
        queryset.update(is_approved=True, is_active=True)
