from .models import Application, SavedJob
from .emails import send_application_notification, send_status_notification

def create_application_service(
    *,
    form,
    candidate,
    job,
):
    application = form.save(commit=False)

    application.candidate = candidate

    application.job = job

    application.save()

    send_application_notification(
        application
    )
    return application

def update_application_status(form):

    application = form.save()

    send_status_notification(
        application
    )

    return application


def save_job(user, job):

    saved_job, created = SavedJob.objects.get_or_create(
        candidate=user,
        job=job,
    )

    return created


def remove_saved_job(user, job):

    SavedJob.objects.filter(
        candidate=user,
        job=job,
    ).delete()