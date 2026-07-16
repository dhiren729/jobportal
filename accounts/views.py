from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CandidateProfile, User
from .forms import CandidateProfileForm, RecruiterProfileForm
from .forms import RegisterForm


def register_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(request, "Registration successful.")

            if user.role == "candidate":
                return redirect("candidate_dashboard")

            return redirect("company_dashboard")

    else:
        form = RegisterForm()

    return render(
        request,
        "accounts/register.html",
        {"form": form}
    )


def login_view(request):

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:

            login(request, user)

            if user.role == "candidate":
                return redirect("candidate_dashboard")

            return redirect("company_dashboard")

        messages.error(request, "Invalid username or password.")

    return render(request, "accounts/login.html")


def logout_view(request):

    logout(request)

    messages.success(request, "Logged out successfully.")

    return redirect("login")


@login_required
def candidate_dashboard(request):

    if request.user.role != "candidate":
        return redirect("login")

    return render(
        request,
        "accounts/candidate_dashboard.html"
    )


@login_required
def recruiter_dashboard(request):

    if request.user.role != "recruiter":
        return redirect("login")

    # Keep the legacy recruiter URL working while using the dashboard that
    # contains the recruiter's job postings and approval statuses.
    return redirect("company_dashboard")


@login_required
def dashboard(request):
    if request.user.role == User.ROLE_RECRUITER:
        return redirect("company_dashboard")

    return redirect("candidate_dashboard")


@login_required
def profile_view(request):
    profile = None
    if request.user.role == User.ROLE_CANDIDATE:
        profile = request.user.candidate_profile

    return render(
        request,
        "accounts/profile.html",
        {
            "profile": profile,
        },
    )


@login_required
def edit_profile(request):
    if request.user.role == User.ROLE_CANDIDATE:
        profile = request.user.candidate_profile

        if request.method == "POST":
            form = CandidateProfileForm(
                request.POST,
                request.FILES,
                instance=profile,
            )

            if form.is_valid():
                form.save()

                messages.success(
                    request,
                    "Profile updated successfully."
                )

                if request.headers.get("HX-Request"):
                    return render(
                        request,
                        "accounts/partials/profile_card.html",
                        {
                            "profile": profile,
                        },
                    )

                return redirect("profile")
        else:
            form = CandidateProfileForm(instance=profile)
    else:
        if request.method == "POST":
            form = RecruiterProfileForm(
                request.POST,
                instance=request.user,
            )

            if form.is_valid():
                form.save()
                messages.success(request, "Profile updated successfully.")
                return redirect("profile")
        else:
            form = RecruiterProfileForm(instance=request.user)

    return render(
        request,
        "accounts/edit_profile.html",
        {
            "form": form,
            "is_recruiter": request.user.role == User.ROLE_RECRUITER,
        },
    )
