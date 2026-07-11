from .models import Job


def create_job_service(form, company):
    job = form.save(commit=False)
    job.company = company
    job.save()
    form.save_m2m()

    return job

def update_job_service(form):
    job = form.save()
    form.save_m2m()
    return job
def delete_job_service(job):
    job.delete()

