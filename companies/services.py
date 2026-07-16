from .models import Company


def create_company(form, user):
    company = form.save(commit=False)
    company.owner = user
    company.save()
    return company


def update_company(form):
    company = form.save(commit=False)
    company.is_approved = False
    company.save()
    return company
