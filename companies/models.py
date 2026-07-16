from django.db import models
from django.conf import settings

# Create your models here.


class Company(models.Model):

    INDUSTRY_CHOICES = [
        ("IT", "Information Technology"),
        ("FINANCE", "Finance"),
        ("HEALTHCARE", "Healthcare"),
        ("EDUCATION", "Education"),
        ("MANUFACTURING", "Manufacturing"),
        ("OTHER", "Other"),
    ]

    COMPANY_SIZE_CHOICES = [
        ("1-10", "1-10 Employees"),
        ("11-50", "11-50 Employees"),
        ("51-200", "51-200 Employees"),
        ("201-500", "201-500 Employees"),
        ("500+", "500+ Employees"),
    ]

    owner = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="company"
    )

    company_name = models.CharField(max_length=200)

    logo = models.ImageField(
        upload_to="company_logos/",
        blank=True,
        null=True,
    )

    website = models.URLField(blank=True)

    industry = models.CharField(
        max_length=30,
        choices=INDUSTRY_CHOICES,
        default="OTHER",
    )

    company_size = models.CharField(
        max_length=20,
        choices=COMPANY_SIZE_CHOICES,
        blank=True,
    )

    founded_year = models.PositiveIntegerField(
        blank=True,
        null=True,
    )

    description = models.TextField()

    address = models.TextField()

    city = models.CharField(max_length=100)

    state = models.CharField(max_length=100)

    country = models.CharField(max_length=100)

    # A company must be reviewed by a staff member before its jobs can be
    # published on the portal.
    is_approved = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.company_name
