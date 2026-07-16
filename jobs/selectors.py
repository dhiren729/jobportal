from .models import Category, Job
from django.shortcuts import get_object_or_404
from django.db.models import Q, Count


def get_active_jobs(search=None, category=None):
    queryset = (
        Job.objects
        .filter(is_active=True, is_approved=True, company__is_approved=True)
        .select_related("company", "category")
        .prefetch_related("skills")
        .order_by("-created_at")
    )

    if search:
        queryset = queryset.filter(
            Q(title__icontains=search) |
            Q(company__company_name__icontains=search) |
            Q(location__icontains=search)
        )

    if category:
        queryset = queryset.filter(category__id=category)

    return queryset

def get_job_by_slug(slug):
    return get_object_or_404(
        Job.objects.select_related(
            "company",
            "category",
        ).prefetch_related("skills"),
        slug=slug,
        is_active=True,
        is_approved=True,
        company__is_approved=True,
    )
def get_categories():
    return Category.objects.order_by("name")

def get_job_for_recruiter(job_id, company):
    return get_object_or_404(
        Job,
        id=job_id,
        company=company,
    )
def get_jobs_for_company(company):
    return (
        Job.objects
        .filter(company=company)
        .select_related("category")
        .order_by("-created_at")
    )

def get_job_category_chart(company):

    queryset = (
        Job.objects
        .filter(company=company)
        .values("category__name")
        .annotate(total=Count("id"))
    )

    labels = []
    data = []

    for row in queryset:

        labels.append(
            row["category__name"] or "Uncategorized"
        )

        data.append(
            row["total"]
        )

    return {
        "labels": labels,
        "data": data,
    }
