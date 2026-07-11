from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from accounts.decorators import recruiter_required
from .forms import CompanyForm
from .models import Company
from .selectors import  get_company_for_user,get_dashboard_stats,get_company_public
from .services import update_company, create_company
from applications.selectors import get_recruiter_dashboard, get_application_status_chart
from jobs.selectors import get_job_category_chart
# Create your views here.
@recruiter_required
def create_company(request):

    if Company.objects.filter(user=request.user).exists():
        messages.info(
            request,
            "You already have a company profile."
        )
        return redirect("company_detail")

    if request.method == "POST":

        form = CompanyForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():
         create_company(
            form=form,
            user=request.user,
            )

        messages.success(
                request,
                "Company created successfully."
            )

        return redirect("company_detail")

    else:
        form = CompanyForm()

    return render(
        request,
        "companies/company_form.html",
        {
            "form": form,
        },
    )


@recruiter_required
def company_detail(request):

    company = get_object_or_404(
        Company,
        user=request.user
    )

    return render(
        request,
        "companies/company_detail.html",
        {
            "company": company,
        },
    )


@recruiter_required
def edit_company(request):

    company = get_company_for_user(request.user)

    if request.method == "POST":

        form = CompanyForm(
            request.POST,
            request.FILES,
            instance=company,
        )

        if form.is_valid():

            update_company(form)

            messages.success(
                request,
                "Company updated successfully."
            )

            return redirect("company_detail")

    else:

        form = CompanyForm(
            instance=company,
        )

    return render(
        request,
        "companies/company_form.html",
        {
            "form": form,
            "is_edit": True,
        },
    )



@recruiter_required
def dashboard(request):
    company = get_company_for_user(request.user)

    stats = get_dashboard_stats(company)

    return render(
        request,
        "companies/dashboard.html",
        {
            "company": company,
            "stats": stats,
        },
    )

@recruiter_required
def company_dashboard(request):

    company = get_company_for_user(
        request.user
    )

    dashboard = get_recruiter_dashboard(
        company
    )

    job_stats = get_dashboard_stats(
        company
    )

    application_chart = get_application_status_chart(company)

    category_chart = get_job_category_chart(company)

    context = {
      **dashboard,
      **job_stats,
      "company": company,
      "application_chart": application_chart,
      "category_chart": category_chart,
    }

    return render(
        request,
        "companies/dashboard.html",
        context,
    )
def company_detail(request, company_id):

    company = get_company_public(company_id)

    jobs = (
        company.jobs
        .filter(is_active=True)
        .order_by("-created_at")
    )

    return render(
        request,
        "companies/company_detail.html",
        {
            "company": company,
            "jobs": jobs,
        },
    )