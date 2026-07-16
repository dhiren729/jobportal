from django.contrib import messages
from django.shortcuts import redirect, render
from django.core.paginator import Paginator
from accounts.decorators import recruiter_required
from .selectors import get_active_jobs, get_categories, get_job_by_slug,  get_job_for_recruiter, get_jobs_for_company
from companies.selectors import get_company_for_user
from .forms import JobForm
from .services import create_job_service, delete_job_service, update_job_service
from applications.selectors import has_applied
def job_list(request):

    search = request.GET.get("search", "").strip()

    category = request.GET.get("category")

    jobs = get_active_jobs(
        search=search,
        category=category,
    )
    
    paginator = Paginator(jobs, 10)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)
    
    categories = get_categories()

    template = "jobs/job_list.html"

    if request.headers.get("HX-Request"):
        template = "jobs/partials/job_cards.html"

    return render(
        request,
        template,
        {
           "jobs": page_obj,
            "page_obj": page_obj,
            "categories": categories,
            "search": search,
            "selected_category": category,
        },
    )
def job_detail(request, slug):
    job = get_job_by_slug(slug)

    already_applied = False

    if (
        request.user.is_authenticated
        and request.user.role == "candidate"
    ):
        already_applied = has_applied(
            request.user,
            job,
        )

    return render(
          request,
         "jobs/job_detail.html",
        {
            "job": job,
            "already_applied": already_applied,
        },
    )

@recruiter_required
def create_job(request):

    company = get_company_for_user(request.user)

    if not company.is_approved:
        messages.warning(
            request,
            "Your company must be approved by an admin before you can post jobs."
        )
        return redirect("my_company_detail")

    if request.method == "POST":

        form = JobForm(request.POST)

        if form.is_valid():

            create_job_service(
                form=form,
                company=company,
            )

            messages.success(
                request,
                "Job submitted successfully and is awaiting admin approval."
            )

            return redirect("company_dashboard")

        else:
            print(form.errors)

    else:
        form = JobForm()

    return render(
        request,
        "jobs/job_form.html",
        {
            "form": form,
            "is_edit": False,
        },
    )
@recruiter_required
def edit_job(request, job_id):

    company = get_company_for_user(request.user)

    job = get_job_for_recruiter(
        job_id=job_id,
        company=company,
    )

    if request.method == "POST":

        form = JobForm(
            request.POST,
            instance=job,
        )

        if form.is_valid():

            update_job_service(form)

            messages.success(
                request,
                "Job update submitted and is awaiting admin approval."
            )

            return redirect("manage_jobs")

    else:

        form = JobForm(instance=job)

    return render(
        request,
        "jobs/job_form.html",
        {
            "form": form,
            "is_edit": True,
        },
    )


@recruiter_required
def delete_job(request, job_id):

    company = get_company_for_user(request.user)

    job = get_job_for_recruiter(
        job_id=job_id,
        company=company,
    )

    if request.method == "POST":

        delete_job_service(job)

        messages.success(
            request,
            "Job deleted successfully."
        )

        return redirect("manage_jobs")

    return render(
        request,
        "jobs/job_confirm_delete.html",
        {
            "job": job,
        },
    )

@recruiter_required
def manage_jobs(request):

    company = get_company_for_user(request.user)

    jobs = get_jobs_for_company(company)

    return render(
        request,
        "jobs/manage_jobs.html",
        {
            "jobs": jobs,
        },
    )
