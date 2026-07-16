from django import forms
from .models import Company


class CompanyForm(forms.ModelForm):

    class Meta:
        model = Company

        fields = (
            "company_name",
            "logo",
            "website",
            "industry",
            "company_size",
            "founded_year",
            "description",
            "address",
            "city",
            "state",
            "country",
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

            "industry": forms.Select(attrs={
                "class": "form-select",
            }),

            "company_size": forms.Select(attrs={
                "class": "form-select",
            }),

            "founded_year": forms.NumberInput(attrs={
                "class": "form-control",
            }),

            "address": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3,
            }),
        }
