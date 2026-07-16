from .models import Job


def create_job_service(form, company):
    job = form.save(commit=False)
    job.company = company
    job.status = "PENDING"
    job.save()
    form.save_m2m()

    return job

def update_job_service(form):
    # Material recruiter changes require a fresh staff review.
    job = form.save(commit=False)
    job.is_active = False
    job.is_approved = False
    job.save()
    form.save_m2m()
    return job
def delete_job_service(job):
    job.delete()

