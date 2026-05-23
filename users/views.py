from django.contrib.auth import authenticate, get_user_model, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from projects.service import paginate_queryset
from users.constants import (
    FILTER_OWNERS_OF_FAVORITE,
    FILTER_OWNERS_OF_PARTICIPATING,
    FILTER_INTERESTED_IN_MY,
    FILTER_PARTICIPANTS_OF_MY,
)
from users.forms import EditProfileForm, LoginForm, RegisterForm

from team_finder.constants import PROJECTS_PER_PAGE as PAGE_SIZE

User = get_user_model()

FILTER_QUERYSETS = {
    FILTER_OWNERS_OF_FAVORITE: lambda u: User.objects.filter(
        owned_projects__in=u.favorites.all()
    ).distinct(),
    FILTER_OWNERS_OF_PARTICIPATING: lambda u: User.objects.filter(
        owned_projects__in=u.participated_projects.all()
    ).distinct(),
    FILTER_INTERESTED_IN_MY: lambda u: User.objects.filter(
        favorites__owner=u
    ).distinct(),
    FILTER_PARTICIPANTS_OF_MY: lambda u: User.objects.filter(
        participated_projects__owner=u
    ).exclude(id=u.id).distinct(),
}


def users_list(request):
    participants = User.objects.order_by("id")
    active_filter = request.GET.get("filter")

    if active_filter and request.user.is_authenticated:
        builder = FILTER_QUERYSETS.get(active_filter)
        if builder:
            participants = builder(request.user).order_by("id")

    page_obj = paginate_queryset(request, participants, PAGE_SIZE)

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
        {"user": user},
    )


def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("projects:project_list")

    return render(
        request,
        "users/register.html",
        {"form": form},
    )


def user_login(request):
    form = LoginForm(request.POST or None)
    if form.is_valid():
        user = authenticate(
            request,
            email=form.cleaned_data["email"],
            password=form.cleaned_data["password"],
        )
        if user:
            login(request, user)
            return redirect("projects:project_list")
        form.add_error(None, "Неверный имейл или пароль")

    return render(
        request,
        "users/login.html",
        {"form": form},
    )


@login_required
def edit_profile(request):
    form = EditProfileForm(
        request.POST or None,
        request.FILES or None,
        instance=request.user,
    )
    if form.is_valid():
        form.save()
        return redirect("users:user_detail", id=request.user.id)

    return render(
        request,
        "users/edit_profile.html",
        {"form": form},
    )


@login_required
def change_password(request):
    form = PasswordChangeForm(request.user, request.POST or None)
    if form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        return redirect("users:user_detail", id=request.user.id)

    return render(
        request,
        "users/change_password.html",
        {"form": form},
    )


def user_logout(request):
    logout(request)
    return redirect("projects:project_list")
