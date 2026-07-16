from datetime import date

from django.test import TestCase

from accounts.models import User
from companies.models import Company
from .forms import JobForm
from .models import Category, Skill
from .services import create_job_service


class JobApprovalTests(TestCase):
    def test_recruiter_submission_is_pending_admin_approval(self):
        recruiter = User.objects.create_user(
            username="recruiter",
            email="recruiter@example.com",
            password="test-password",
            role=User.ROLE_RECRUITER,
        )
        company = Company.objects.create(
            owner=recruiter,
            company_name="Example Ltd",
            description="Example company",
            address="1 Main Street",
            city="Pune",
            state="Maharashtra",
            country="India",
        )
        category = Category.objects.create(name="Engineering", slug="engineering")
        skill = Skill.objects.create(name="Python")
        form = JobForm(
            data={
                "category": category.id,
                "skills": [skill.id],
                "title": "Python Developer",
                "description": "Build Django applications.",
                "requirements": "Python",
                "responsibilities": "Develop features",
                "salary_min": "50000",
                "salary_max": "70000",
                "experience_min": 1,
                "experience_max": 3,
                "job_type": "FULL_TIME",
                "work_mode": "REMOTE",
                "vacancies": 1,
                "location": "Pune",
                "deadline": date.today().isoformat(),
            }
        )

        self.assertTrue(form.is_valid(), form.errors)
        job = create_job_service(form, company)

        self.assertFalse(job.is_approved)
        self.assertFalse(job.is_active)
