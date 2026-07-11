from django.urls import path

from . import views

urlpatterns = [

    path(
        "apply/<slug:slug>/",
        views.apply_job,
        name="apply_job",
    ),
    path(
       "job/<int:job_id>/",
       views.recruiter_applications,
       name="recruiter_applications",
    ),
    path(
         "update/<int:application_id>/",
         views.update_application,
         name="update_application",
    ),
    path(
       "dashboard/",
       views.candidate_dashboard,
       name="candidate_dashboard",
    ),
    path(
       "saved/",
       views.saved_jobs,
       name="saved_jobs",
    ),

    path(
      "save/<int:job_id>/",
      views.save_job_view,
      name="save_job",
    ),

    path(
      "remove/<int:job_id>/",
      views.remove_saved_job_view,
      name="remove_saved_job",
   ),

]