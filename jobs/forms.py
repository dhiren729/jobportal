from django import forms
from .models import Job

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = [
    "category",
    "title",
    "description",
    "requirements",
    "responsibilities",
    "skills",
    "salary_min",
    "salary_max",
    "experience_min",
    "experience_max",
    "job_type",
    "work_mode",
    "vacancies",
    "location",
    "deadline",
    "is_active",
]

        widgets = {
            "category": forms.Select(attrs={"class": "form-control"}),
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control"}),
            "location": forms.TextInput(attrs={"class": "form-control"}),
            "salary_min": forms.NumberInput(attrs={"class": "form-control", "step": "0.01", "min": "0"}),
            "salary_max": forms.NumberInput(attrs={"class": "form-control", "step": "0.01", "min": "0"}),
            "responsibilities": forms.Textarea(attrs={"class": "form-control"}),
            "requirements": forms.Textarea(attrs={"class": "form-control"}),
            "skills": forms.Textarea(attrs={"class": "form-control"}),
            "experience_min": forms.NumberInput(attrs={"class": "form-control", "min": "0"}),
            "experience_max": forms.NumberInput(attrs={"class": "form-control", "min": "0"}),
            "job_type": forms.Select(attrs={"class": "form-control"}),  
            "work_mode": forms.Select(attrs={"class": "form-control"}),
            "vacancies": forms.NumberInput(attrs={"class": "form-control", "min": "1"}),
            "deadline": forms.DateInput(attrs={"class": "form-control", "type": "date"}),   
            "is_active": forms.CheckboxInput(attrs={"class": "form-check-input"}),

        }