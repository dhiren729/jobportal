from django import forms
from .models import Company


class CompanyForm(forms.ModelForm):

    class Meta:
        model = Company

        exclude = (
            "user",
            "created_at",
            "updated_at",
        )

        widgets = {
            "company_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Company Name",
            }),

            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
            }),

            "website": forms.URLInput(attrs={
                "class": "form-control",
                "placeholder": "https://example.com",
            }),

            "industry": forms.TextInput(attrs={
                "class": "form-control",
            }),

            "company_size": forms.Select(attrs={
                "class": "form-select",
            }),

            "founded_year": forms.NumberInput(attrs={
                "class": "form-control",
            }),

            "location": forms.TextInput(attrs={
                "class": "form-control",
            }),
        }