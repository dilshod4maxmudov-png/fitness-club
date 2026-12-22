import pytest
from fitness.models import Exercise


@pytest.mark.django_db
def test_exercise_create():
    exercise = Exercise.objects.create(
        name="Push Up",
        duration=30,
        calories=100
    )

    assert exercise.name == "Push Up"