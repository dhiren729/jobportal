from django.shortcuts import get_object_or_404
from jobs.models import Job
from .models import Company
from django.db.models import Count, Q


def get_company_for_user(user):
    return get_object_or_404(
       Company,
       owner=user,
   )



def get_dashboard_stats(company):

    return (
        Job.objects
        .filter(company=company)
        .aggregate(
            total_jobs=Count("id"),
            active_jobs=Count(
                "id",
                filter=Q(is_active=True),
            ),
            inactive_jobs=Count(
                "id",
                filter=Q(is_active=False),
            ),
        )
    )


def get_company_public(company_id):

    return get_object_or_404(
        Company.objects.prefetch_related("jobs"),
        id=company_id,
        is_approved=True,
    )
