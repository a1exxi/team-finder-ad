import pytest
from django.urls import reverse

@pytest.mark.django_db
def test_user_list(client):
    response = client.get(reverse('users:users_list'))
    assert response.status_code == 200

def test_guest_cannot_create_project(client):
    response = client.get(reverse("projects:create_project"))
    assert response.status_code == 302
