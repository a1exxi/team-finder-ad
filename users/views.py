from django.contrib.auth import authenticate, get_user_model, login, logout, update_session_auth_hash
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EditProfileForm, LoginForm, RegisterForm

User = get_user_model()

PAGE_SIZE = 12

FILTER_OWNERS_OF_FAVORITE = "owners-of-favorite-projects"
FILTER_OWNERS_OF_PARTICIPATING = "owners-of-participating-projects"
FILTER_INTERESTED_IN_MY = "interested-in-my-projects"
FILTER_PARTICIPANTS_OF_MY = "participants-of-my-projects"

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

    page = request.GET.get("page")
    paginator = Paginator(participants, PAGE_SIZE)
    page_obj = paginator.get_page(page)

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
            user = authenticate(
                request,
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"],
            )
            if user:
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