from http import HTTPStatus

from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from projects.forms import ProjectForm
from projects.models import Project, STATUS_CLOSED, STATUS_OPEN
from projects.service import paginate_queryset
from team_finder.constants import PROJECTS_PER_PAGE


def home_redirect(request):
    return redirect("projects:project_list")


def project_list(request):
    projects = Project.objects.select_related("owner").annotate(
        participants_count=Count("participants")
    ).all()
    page_obj = paginate_queryset(request, projects)
    return render(
        request,
        "projects/project_list.html",
        {
            "projects": page_obj,
            "page_obj": page_obj,
        },
    )


@require_POST
def toggle_favorite(request, project_id):
    if not request.user.is_authenticated:
        return JsonResponse(
            {"status": "error", "message": "Authentication required"},
            status=HTTPStatus.FORBIDDEN,
        )

    project = get_object_or_404(Project, pk=project_id)
    if (favorited := not request.user.favorites.filter(pk=project.pk).exists()):
        request.user.favorites.add(project)
    else:
        request.user.favorites.remove(project)

    return JsonResponse(
        {
            "status": "ok",
            "favorited": favorited,
        }
    )


@login_required
def favorite_projects(request):
    projects = request.user.favorites.select_related("owner").annotate(
        participants_count=Count("participants")
    ).all()
    page_obj = paginate_queryset(request, projects)
    return render(
        request,
        "projects/favorite_projects.html",
        {
            "projects": page_obj,
            "page_obj": page_obj,
        },
    )


def project_detail(request, project_id):
    project = get_object_or_404(
        Project.objects.select_related("owner").prefetch_related("participants"),
        pk=project_id,
    )
    return render(
        request,
        "projects/project-details.html",
        {"project": project},
    )


@require_POST
@login_required
def complete_project(request, project_id):
    project = get_object_or_404(Project, pk=project_id)

    if project.owner != request.user:
        return JsonResponse(
            {"status": "error", "message": "Forbidden"},
            status=HTTPStatus.FORBIDDEN,
        )

    if project.status != STATUS_OPEN:
        return JsonResponse(
            {"status": "error", "message": "Project already closed"},
            status=HTTPStatus.BAD_REQUEST,
        )

    project.status = STATUS_CLOSED
    project.save(update_fields=["status"])

    return JsonResponse(
        {
            "status": "ok",
            "project_status": STATUS_CLOSED,
        }
    )


@require_POST
@login_required
def toggle_participate(request, project_id):
    project = get_object_or_404(Project, pk=project_id)

    if request.user == project.owner:
        return JsonResponse(
            {"status": "error", "message": "Owner cannot participate"},
            status=HTTPStatus.BAD_REQUEST,
        )

    if (participating := not project.participants.filter(pk=request.user.pk).exists()):
        project.participants.add(request.user)
    else:
        project.participants.remove(request.user)

    return JsonResponse(
        {
            "status": "ok",
            "participating": participating,
        }
    )


@login_required
def create_project(request):
    form = ProjectForm(request.POST or None)
    if form.is_valid():
        project = form.save(commit=False)
        project.owner = request.user
        project.save()
        project.participants.add(request.user)
        return redirect("projects:project-detail", project_id=project.pk)

    return render(
        request,
        "projects/create-project.html",
        {
            "form": form,
            "is_edit": False,
        },
    )


@login_required
def edit_project(request, project_id):
    project = get_object_or_404(Project, pk=project_id)

    if project.owner != request.user:
        return redirect("projects:project-detail", project_id=project.pk)

    form = ProjectForm(request.POST or None, instance=project)
    if form.is_valid():
        project = form.save()
        return redirect("projects:project-detail", project_id=project.pk)

    return render(
        request,
        "projects/create-project.html",
        {
            "form": form,
            "is_edit": True,
        },
    )
