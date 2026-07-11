from django.contrib import messages
from django.shortcuts import redirect, render , get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.decorators import candidate_required,recruiter_required
from accounts.selectors import get_profile_completion
from jobs.selectors import get_job_by_slug,get_job_for_recruiter
from .forms import ApplicationForm,ApplicationStatusForm
from .services import create_application_service, update_application_status , save_job, remove_saved_job
from .selectors import has_applied,get_applications_for_job,get_application_for_recruiter,get_candidate_dashboard ,get_saved_jobs
from companies.selectors import get_company_for_user
from jobs.models import Job
@login_required
@candidate_required
def apply_job(request, slug):

    job = get_job_by_slug(slug)

    if has_applied(request.user, job):

     messages.warning(
        request,
        "You have already applied for this job."
    )
     return redirect(
            "job_detail",
            slug=job.slug,
        )

    if request.method == "POST":

        form = ApplicationForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():

            create_application_service(
                form=form,
                candidate=request.user,
                job=job,
            )

            messages.success(
                request,
                "Application submitted successfully."
            )

            return redirect(
                "job_detail",
                slug=job.slug,
            )

    else:

        form = ApplicationForm()

    return render(
        request,
        "applications/apply_job.html",
        {
            "form": form,
            "job": job,
        },
    )

@recruiter_required
def recruiter_applications(request, job_id):

    company = get_company_for_user(request.user)

    job = get_job_for_recruiter(
        job_id=job_id,
        company=company,
    )

    applications = get_applications_for_job(job)

    return render(
        request,
        "applications/recruiter_applications.html",
        {
            "job": job,
            "applications": applications,
        },
    )

@recruiter_required
def update_application(request, application_id):

    company = get_company_for_user(request.user)

    application = get_application_for_recruiter(
        application_id,
        company,
    )

    if request.method == "POST":

        form = ApplicationStatusForm(
            request.POST,
            instance=application,
        )

        if form.is_valid():

            update_application_status(form)

            messages.success(
                request,
                "Application updated successfully."
            )

            return redirect(
                "recruiter_applications",
                job_id=application.job.id,
            )

    else:

        form = ApplicationStatusForm(
            instance=application,
        )

    return render(
        request,
        "applications/update_application.html",
        {
            "form": form,
            "application": application,
        },
    )
@candidate_required
def candidate_dashboard(request):

   dashboard = get_candidate_dashboard(request.user)

   profile = get_profile_completion(
       request.user
)

   context = {
      **dashboard,
      **profile,
}

   return render(
    request,
    "applications/candidate_dashboard.html",
    context,
)

@candidate_required
def save_job_view(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id,
        is_active=True,
    )

    save_job(
        request.user,
        job,
    )

    messages.success(
        request,
        "Job saved successfully."
    )

    return redirect(
        "job_detail",
        slug=job.slug,
    )
@candidate_required
def remove_saved_job_view(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id,
    )

    remove_saved_job(
        request.user,
        job,
    )

    messages.success(
        request,
        "Job removed."
    )

    return redirect(
        "saved_jobs",
    )
@candidate_required
def saved_jobs(request):

    jobs = get_saved_jobs(
        request.user
    )

    return render(
        request,
        "applications/saved_jobs.html",
        {
            "saved_jobs": jobs,
        },
    )