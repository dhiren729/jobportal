from django.shortcuts import get_object_or_404
from .models import Application, SavedJob
from django.db.models import Count, Q


def get_application(application_id):

    return get_object_or_404(
        Application,
        id=application_id,
    )


def has_applied(candidate, job):

    return Application.objects.filter(
        candidate=candidate,
        job=job,
    ).exists()


def get_applications_for_job(job):

    return (
        Application.objects
        .filter(job=job)
        .select_related(
            "candidate",
            "job",
        )
        .order_by("-applied_at")
    )

def get_application_for_recruiter(application_id, company):

    return get_object_or_404(

        Application.objects.select_related(
            "candidate",
            "job",
        ),

        id=application_id,

        job__company=company,
    )

def get_candidate_dashboard(user):

    applications = (
        Application.objects
        .filter(candidate=user)
        .select_related(
            "job",
            "job__company",
        )
        .order_by("-applied_at")
    )

    stats = applications.aggregate(

        total=Count("id"),

        pending=Count(
            "id",
            filter=Q(status="pending")
        ),

        shortlisted=Count(
            "id",
            filter=Q(status="shortlisted")
        ),

        accepted=Count(
            "id",
            filter=Q(status="accepted")
        ),

        rejected=Count(
            "id",
            filter=Q(status="rejected")
        ),
    )

    return {
        "applications": applications[:5],
        "stats": stats,
    }

def get_recruiter_dashboard(company):

    applications = (
        Application.objects
        .filter(job__company=company)
        .select_related(
            "candidate",
            "job",
        )
        .order_by("-applied_at")
    )

    stats = applications.aggregate(

        total=Count("id"),

        pending=Count(
            "id",
            filter=Q(status="pending")
        ),

        shortlisted=Count(
            "id",
            filter=Q(status="shortlisted")
        ),

        accepted=Count(
            "id",
            filter=Q(status="accepted")
        ),

        rejected=Count(
            "id",
            filter=Q(status="rejected")
        ),
    )

    return {
        "applications": applications[:10],
        "stats": stats,
    }

def get_saved_jobs(user):

    return (
        SavedJob.objects
        .filter(candidate=user)
        .select_related(
            "job",
            "job__company",
        )
    )

def get_application_status_chart(company):

    queryset = (
        Application.objects
        .filter(job__company=company)
        .values("status")
        .annotate(total=Count("id"))
        .order_by("status")
    )

    labels = []
    data = []

    for row in queryset:
        labels.append(row["status"].title())
        data.append(row["total"])

    return {
        "labels": labels,
        "data": data,
    }