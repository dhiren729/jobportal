from django.db import models
from django.conf import settings
from jobs.models import Skill
# Create models here.
from django.contrib.auth.models import AbstractUser


#model for login and registration
class User(AbstractUser):

    ROLE_CANDIDATE = "candidate"
    ROLE_RECRUITER = "recruiter"

    ROLE_CHOICES = [
        (ROLE_CANDIDATE, "Candidate"),
        (ROLE_RECRUITER, "Recruiter"),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='candidate'
    )

    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username
    


#model for candidate profile&other details
class CandidateProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="candidate_profile"
    )

    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)

    bio = models.TextField(blank=True)

    education = models.TextField(blank=True)

    experience = models.TextField(blank=True)

    skills = models.ManyToManyField(
    Skill,
    blank=True,
    related_name="candidates"
    )

    resume = models.FileField(
        upload_to="resumes/",
        blank=True,
        null=True
    )

    profile_picture = models.ImageField(
        upload_to="profile_pictures/",
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.user.username} Profile"
    
