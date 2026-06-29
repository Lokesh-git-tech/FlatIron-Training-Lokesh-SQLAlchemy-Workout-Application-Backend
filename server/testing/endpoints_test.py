from app import app
from models import (
    db,
    Workout,
    Exercise,
    WorkoutExercise
)


# -----------------------------------------
# Workout Endpoints
# -----------------------------------------

def test_get_workouts(test_client):

    response = test_client.get("/workouts")

    assert response.status_code == 200

    data = response.get_json()

    assert isinstance(data, list)


def test_get_single_workout(test_client):

    workout = Workout.query.first()

    response = test_client.get(f"/workouts/{workout.id}")

    assert response.status_code == 200

    data = response.get_json()

    assert data["id"] == workout.id


def test_delete_workout(test_client):

    workout = Workout.query.first()

    response = test_client.delete(f"/workouts/{workout.id}")

    assert response.status_code == 200


# -----------------------------------------
# Exercise Endpoints
# -----------------------------------------

def test_get_exercises(test_client):

    response = test_client.get("/exercises")

    assert response.status_code == 200

    data = response.get_json()

    assert isinstance(data, list)


def test_get_single_exercise(test_client):

    exercise = Exercise.query.first()

    response = test_client.get(f"/exercises/{exercise.id}")

    assert response.status_code == 200

    data = response.get_json()

    assert data["id"] == exercise.id


def test_delete_exercise(test_client):

    exercise = Exercise.query.first()

    response = test_client.delete(f"/exercises/{exercise.id}")

    assert response.status_code == 200


# -----------------------------------------
# POST Workout
# -----------------------------------------

def test_create_workout(test_client):

    response = test_client.post(
        "/workouts",
        json={
            "date": "2026-07-01",
            "duration_minutes": 45,
            "notes": "Morning Workout"
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["duration_minutes"] == 45


# -----------------------------------------
# POST Exercise
# -----------------------------------------

def test_create_exercise(test_client):

    response = test_client.post(
        "/exercises",
        json={
            "name": "Plank",
            "category": "Strength",
            "equipment_needed": False
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["name"] == "Plank"


# -----------------------------------------
# Add Exercise to Workout
# -----------------------------------------

def test_add_exercise_to_workout(test_client):

    workout = Workout.query.first()

    exercise = Exercise(
        name="Jump Rope",
        category="Cardio",
        equipment_needed=False
    )

    db.session.add(exercise)
    db.session.commit()

    response = test_client.post(
        f"/workouts/{workout.id}/exercises/{exercise.id}/workout_exercises",
        json={
            "reps": 25,
            "sets": 3,
            "duration_seconds": None
        }
    )

    assert response.status_code == 201

    relationship = WorkoutExercise.query.filter_by(
        workout_id=workout.id,
        exercise_id=exercise.id
    ).first()

    assert relationship is not None