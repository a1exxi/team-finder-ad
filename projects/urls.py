from django.urls import path

from .views import (
    project_list,
    favorite_projects,
    toggle_favorite,
    project_detail,
    complete_project,
    toggle_participate,
    create_project,
    edit_project
)

app_name = "projects"

urlpatterns = [
    path("list/", project_list, name="project_list"),
    path("favorites/", favorite_projects, name="favorite_projects"),
    path("create-project/", create_project, name="create_project"),
    path("<int:project_id>/", project_detail, name="project-detail"),
    path("<int:project_id>/edit/", edit_project, name="edit_project"),
    path("<int:project_id>/complete/", complete_project, name="complete_project"),
    path("<int:project_id>/toggle-favorite/", toggle_favorite, name="toggle_favorite"),
    path("<int:project_id>/toggle-participate/", toggle_participate, name="toggle_participate"),
]
