import pytest
from django.urls import reverse
from users.models import User


@pytest.mark.django_db
def test_user_can_register(client):
    response = client.post(reverse("users:register"), {
        "name": "Petr",
        "surname": "Ivanov",
        "email": "allcash@test.com",
        "password": "0101011213123",
    })

    assert response.status_code == 302
    assert User.objects.filter(email="allcash@test.com").exists()