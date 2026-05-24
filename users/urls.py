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
    path("list/", users_list, name="users_list"),
    path("<int:id>/", user_detail, name="user_detail"),
    path("register/", register, name="register"),
    path("login/", user_login, name="login"),
    path("edit-profile/", edit_profile, name="edit_profile"),
    path("change-password/", change_password, name="change_password"),
    path("logout/", user_logout, name="logout"),
]
