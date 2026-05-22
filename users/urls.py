from django.urls import path

from .views import (
    users_list,
    user_detail,
    register,
    user_login,
    edit_profile,
    change_password,
    user_logout,
)

app_name = "users"

urlpatterns = [
    path("users/list/", users_list, name="users_list"),
    path("users/<int:id>/", user_detail, name="user_detail"),
    path("users/register/", register, name="register"),
    path("users/login/", user_login, name="login"),
    path("users/edit-profile/", edit_profile, name="edit_profile"),
    path("users/change-password/", change_password, name="change_password"),
    path("users/logout/", user_logout, name="logout"),
]