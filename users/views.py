from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.shortcuts import get_object_or_404, redirect, render

from django.core.paginator import Paginator

from .forms import EditProfileForm, LoginForm, RegisterForm
from .models import User


USERS_PER_PAGE = 12

FILTER_OWNERS_OF_FAVORITE = "owners-of-favorite-projects"
FILTER_OWNERS_OF_PARTICIPATING = "owners-of-participating-projects"
FILTER_INTERESTED_IN_MY = "interested-in-my-projects"
FILTER_PARTICIPANTS_OF_MY = "participants-of-my-projects"


def users_list(request):
    participants = User.objects.all().order_by("id")
    active_filter = request.GET.get("filter")

    if active_filter and request.user.is_authenticated:
        if active_filter == FILTER_OWNERS_OF_FAVORITE:
            participants = User.objects.filter(
                owned_projects__in=request.user.favorites.all(),
            ).distinct()

        elif active_filter == FILTER_OWNERS_OF_PARTICIPATING:
            participants = User.objects.filter(
                owned_projects__in=request.user.participated_projects.all(),
            ).distinct()

        elif active_filter == FILTER_INTERESTED_IN_MY:
            participants = User.objects.filter(
                favorites__owner=request.user,
            ).distinct()

        elif active_filter == FILTER_PARTICIPANTS_OF_MY:
            participants = User.objects.filter(
                participated_projects__owner=request.user,
            ).exclude(
                id=request.user.id,
            ).distinct()

        participants = participants.order_by("id")

    page_number = request.GET.get("page")
    paginator = Paginator(participants, USERS_PER_PAGE)
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        "users/participants.html",
        {
            "participants": page_obj,
            "page_obj": page_obj,
            "active_filter": active_filter,
        },
    )


def user_detail(request, id):
    user = get_object_or_404(User, pk=id)

    return render(
        request,
        "users/user-details.html",
        {
            "user": user,
        },
    )


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("projects:project_list")
    else:
        form = RegisterForm()

    return render(
        request,
        "users/register.html",
        {"form": form},
    )


def user_login(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            user = authenticate(request, email=email, password=password)

            if user is not None:
                login(request, user)
                return redirect("projects:project_list")

            form.add_error(None, "Неверный имейл или пароль")
    else:
        form = LoginForm()

    return render(
        request,
        "users/login.html",
        {"form": form},
    )


@login_required
def edit_profile(request):
    if request.method == "POST":
        form = EditProfileForm(
            request.POST,
            request.FILES,
            instance=request.user,
        )

        if form.is_valid():
            form.save()
            return redirect("users:user_detail", id=request.user.id)
    else:
        form = EditProfileForm(instance=request.user)

    return render(
        request,
        "users/edit_profile.html",
        {"form": form},
    )


@login_required
def change_password(request):
    if request.method == "POST":
        form = PasswordChangeForm(request.user, request.POST)

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return redirect("users:user_detail", id=request.user.id)
    else:
        form = PasswordChangeForm(request.user)

    return render(
        request,
        "users/change_password.html",
        {"form": form},
    )


def user_logout(request):
    logout(request)
    return redirect("projects:project_list")