from django.urls import path
from . import views

urlpatterns = [
    path(
        "create/",
        views.create_company,
        name="create_company",
    ),

    path(
        "detail/",
        views.my_company_detail,
        name="my_company_detail",
    ),
    path(
        "edit/",
        views.edit_company,
        name="edit_company",
    ),
    path(
       "dashboard/",
        views.company_dashboard,
        name="company_dashboard",
    ),
    path(
       "<int:company_id>/",
        views.company_detail,
        name="company_detail",
    ),
]