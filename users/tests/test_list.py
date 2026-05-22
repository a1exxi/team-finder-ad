import pytest
from django.urls import reverse

pytestmark = pytest.mark.django_db


class TestPublicAccess:

    def test_users_list_page_returns_success(self, client):
        url = reverse('users:users_list')
        response = client.get(url)
        assert response.status_code == 200, "Страница списка пользователей должна быть публичной"

    def test_anonymous_user_cannot_create_project(self, client):
        url = reverse('projects:create_project')
        response = client.get(url)
        assert response.status_code == 302
        assert '/login' in response.url or '/accounts/login' in response.url