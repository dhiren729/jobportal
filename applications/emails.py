from django.core.mail import send_mail
from django.conf import settings


def send_application_notification(application):

    recruiter_email = application.job.company.owner.email

    send_mail(
        subject="New Job Application",
        message=(
            f"{application.candidate.username} "
            f"has applied for "
            f"{application.job.title}."
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[recruiter_email],
        fail_silently=False,
    )


def send_status_notification(application):

    send_mail(
        subject="Application Status Updated",
        message=(
            f"Your application for "
            f"{application.job.title} "
            f"is now "
            f"{application.get_status_display()}."
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[application.candidate.email],
        fail_silently=False,
    )