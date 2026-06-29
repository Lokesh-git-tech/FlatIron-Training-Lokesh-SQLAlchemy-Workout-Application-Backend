import pytest
from datetime import date

from app import app
from models import (
    db,
    Workout,
    Exercise,
    WorkoutExercise
)


@pytest.fixture
def test_client():

    app.config["TESTING"] = True

    with app.app_context():

        # Clear old data before every test
        db.session.query(WorkoutExercise).delete()
        db.session.query(Workout).delete()
        db.session.query(Exercise).delete()
        db.session.commit()

        workout = Workout(
            date=date.today(),
            duration_minutes=60,
            notes="Chest Day"
        )

        exercise = Exercise(
            name="Bench Press",
            category="Strength",
            equipment_needed=True
        )

        db.session.add(workout)
        db.session.add(exercise)
        db.session.commit()

        workout_exercise = WorkoutExercise(
            workout=workout,
            exercise=exercise,
            reps=10,
            sets=3,
            duration_seconds=None
        )

        db.session.add(workout_exercise)
        db.session.commit()

        yield app.test_client()

        db.session.remove()