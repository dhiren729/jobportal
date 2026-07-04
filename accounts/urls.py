from django.urls import path
from . import views

urlpatterns = [

    # Authentication
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    # Dashboards
    path("dashboard/", views.dashboard, name="dashboard"),
    path(
        "candidate/dashboard/",
        views.candidate_dashboard,
        name="candidate_dashboard"
    ),
    path(
        "recruiter/dashboard/",
        views.recruiter_dashboard,
        name="recruiter_dashboard"
    ),
    path(
        "profile/",
        views.profile_view,
        name="profile",
    ),
    path(
       "profile/edit/",
        views.edit_profile,
        name="edit_profile",
   ),
]