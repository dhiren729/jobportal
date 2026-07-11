from django.db import models
from django.conf import settings
from .validators import validate_resume

class Application(models.Model):

    STATUS_PENDING = "pending"
    STATUS_SHORTLISTED = "shortlisted"
    STATUS_ACCEPTED = "accepted"
    STATUS_REJECTED = "rejected"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_SHORTLISTED, "Shortlisted"),
        (STATUS_ACCEPTED, "Accepted"),
        (STATUS_REJECTED, "Rejected"),
    ]

    candidate = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="applications",
    )

    job = models.ForeignKey(
        "jobs.Job",
        on_delete=models.CASCADE,
        related_name="applications",
    )

    cover_letter = models.TextField()
    
    resume = models.FileField(
    upload_to="resumes/",
    validators=[validate_resume],
)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )

    applied_at = models.DateTimeField(
        auto_now_add=True
    )

class Meta:
    ordering = ["-applied_at"]

    indexes = [
        models.Index(fields=["status"]),
        models.Index(fields=["candidate"]),
        models.Index(fields=["job"]),
    ]

    constraints = [
        models.UniqueConstraint(
            fields=["candidate", "job"],
            name="unique_candidate_job_application",
        )
    ]

    def __str__(self):
        return f"{self.candidate.username} → {self.job.title}"
    
class SavedJob(models.Model):

      candidate = models.ForeignKey(
        "accounts.User",
        on_delete=models.CASCADE,
        related_name="saved_jobs",
    )

      job = models.ForeignKey(
        "jobs.Job",
        on_delete=models.CASCADE,
        related_name="saved_by",
    )

      created_at = models.DateTimeField(
        auto_now_add=True
    )

      class Meta:

        unique_together = (
            "candidate",
            "job",
        )

        ordering = [
            "-created_at",
        ]

      def __str__(self):

        return (
            f"{self.candidate.username} - "
            f"{self.job.title}"
        )