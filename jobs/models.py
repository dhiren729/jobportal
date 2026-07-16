from django.db import models
from django.utils.text import slugify
from companies.models import Company
from django.conf import settings

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Job(models.Model):

    JOB_TYPE_CHOICES = [
        ("FULL_TIME", "Full Time"),
        ("PART_TIME", "Part Time"),
        ("INTERNSHIP", "Internship"),
        ("CONTRACT", "Contract"),
    ]

    WORK_MODE_CHOICES = [
        ("REMOTE", "Remote"),
        ("HYBRID", "Hybrid"),
        ("ONSITE", "On-site"),
    ]
    STATUS_CHOICES = [
    ("PENDING", "Pending"),
    ("APPROVED", "Approved"),
    ("REJECTED", "Rejected"),
   ]
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="jobs"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name="jobs"
    )

    title = models.CharField(max_length=200)

    slug = models.SlugField(
        unique=True,
        blank=True
    )

    description = models.TextField()

    requirements = models.TextField()

    responsibilities = models.TextField()

    skills = models.ManyToManyField(
        Skill,
        related_name="jobs"
    )

    salary_min = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    salary_max = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    experience_min = models.PositiveIntegerField(default=0)

    experience_max = models.PositiveIntegerField(default=0)

    job_type = models.CharField(
        max_length=20,
        choices=JOB_TYPE_CHOICES
    )

    work_mode = models.CharField(
        max_length=20,
        choices=WORK_MODE_CHOICES
    )

    vacancies = models.PositiveIntegerField(default=1)

    location = models.CharField(max_length=150)

    deadline = models.DateField()

    is_active = models.BooleanField(default=True)

    # Recruiters submit jobs for review; staff approve them from Django admin.
    is_approved = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    status = models.CharField(
    max_length=20,
    choices=STATUS_CHOICES,
    default="PENDING",
)

    approved_by = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="approved_jobs",
)

    approved_at = models.DateTimeField(
    null=True,
    blank=True,
)
  
    class Meta:
     ordering = ["-created_at"]

     indexes = [
        models.Index(fields=["is_active"]),
        models.Index(fields=["created_at"]),
        models.Index(fields=["deadline"]),
        models.Index(fields=["location"]),
    ]
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
