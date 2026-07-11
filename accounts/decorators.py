from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect


def recruiter_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect("login")

        if request.user.role != "recruiter":
            messages.error(
                request,
                "Only recruiters can access this page."
            )
            return redirect("profile")

        return view_func(request, *args, **kwargs)

    return wrapper

def candidate_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect("login")

        if request.user.role != "candidate":
            messages.error(
                request,
                "Only candidates can access this page."
            )
            return redirect("home")

        return view_func(request, *args, **kwargs)

    return wrapper