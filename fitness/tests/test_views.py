import pytest
from django.contrib.auth import get_user_model


@pytest.mark.django_db
def test_exercises_view(client):
    User = get_user_model()

    user = User.objects.create_user(
        username="testuser",
        password="12345678"
    )

    client.force_login(user)

    response = client.get('/fitness/exercises/')

    assert response.status_code == 200