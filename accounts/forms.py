from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
from .models import CandidateProfile
from pathlib import Path


class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = (
            "username",
            "email",
            "role",
            "password1",
            "password2",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                "class": "form-control"
            })
class CandidateProfileForm(forms.ModelForm):

    class Meta:
        model = CandidateProfile

        fields = [
            "phone",
            "address",
            "city",
            "bio",
            "education",
            "experience",
            "skills",
            "resume",
            "profile_picture",
        ]

        widgets = {
            "phone": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Phone Number"
            }),

            "address": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 3
            }),

            "city": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "bio": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),

            "education": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),

            "experience": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),

            "skills": forms.CheckboxSelectMultiple(attrs={
                "class": "form-control",
                "rows": 3
            }),
        }
        
    def clean_resume(self):
     resume = self.cleaned_data.get("resume")

     if not resume:
        return resume

     allowed_extensions = [".pdf", ".doc", ".docx"]

     extension = Path(resume.name).suffix.lower()

     if extension not in allowed_extensions:
        raise forms.ValidationError(
            "Only PDF, DOC and DOCX files are allowed."
        )

     return resume
    
    def clean_profile_picture(self):
     picture = self.cleaned_data.get("profile_picture")
 
     if not picture:
        return picture
 
     allowed_extensions = [".jpg", ".jpeg", ".png", ".webp"]
 
     extension = Path(picture.name).suffix.lower()
 
     if extension not in allowed_extensions:
        raise forms.ValidationError(
            "Only JPG, JPEG, PNG and WEBP images are allowed."
        )
 
     max_size = 2 * 1024 * 1024  # 2 MB
 
     if picture.size > max_size:
        raise forms.ValidationError(
            "Image size must not exceed 2 MB."
        )
 
     return picture


class RecruiterProfileForm(forms.ModelForm):

    class Meta:
       model = User
       fields = [
           "username",
           "first_name",
           "last_name",
           "email",
       ]

       widgets = {
           "username": forms.TextInput(attrs={"class": "form-control", "placeholder": "Username"}),
           "first_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "First Name"}),
           "last_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Last Name"}),
           "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Email Address"}),
       }