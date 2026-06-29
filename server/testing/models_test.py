import pytest
from datetime import date

from app import app
from models import (
    db,
    Workout,
    Exercise,
    WorkoutExercise
)


class TestWorkout:

    def test_create_workout(self, test_client):

        workout = Workout(
            date=date.today(),
            duration_minutes=45,
            notes="Leg Day"
        )

        db.session.add(workout)
        db.session.commit()

        assert workout.id is not None
        assert workout.duration_minutes == 45


class TestExercise:

    def test_create_exercise(self, test_client):

        exercise = Exercise(
            name="Squats",
            category="Strength",
            equipment_needed=False
        )

        db.session.add(exercise)
        db.session.commit()

        assert exercise.id is not None
        assert exercise.name == "Squats"


class TestWorkoutExercise:

    def test_relationships(self, test_client):

        workout = Workout(
            date=date.today(),
            duration_minutes=60,
            notes="Back Workout"
        )

        exercise = Exercise(
            name="Deadlift",
            category="Strength",
            equipment_needed=True
        )

        db.session.add_all([
            workout,
            exercise
        ])
        db.session.commit()

        workout_exercise = WorkoutExercise(
            workout=workout,
            exercise=exercise,
            reps=8,
            sets=4
        )

        db.session.add(workout_exercise)
        db.session.commit()

        assert workout_exercise.workout == workout
        assert workout_exercise.exercise == exercise

        assert exercise in workout.exercises
        assert workout in exercise.workouts


class TestValidations:

    def test_invalid_duration(self, test_client):

        with pytest.raises(ValueError):

            Workout(
                date=date.today(),
                duration_minutes=-5
            )

    def test_invalid_category(self, test_client):

        with pytest.raises(ValueError):

            Exercise(
                name="Swimming",
                category="Water",
                equipment_needed=False
            )

    def test_blank_name(self, test_client):

        with pytest.raises(ValueError):

            Exercise(
                name="",
                category="Cardio",
                equipment_needed=False
            )

    def test_negative_reps(self, test_client):

        workout = Workout(
            date=date.today(),
            duration_minutes=30
        )

        exercise = Exercise(
            name="Burpees",
            category="Cardio",
            equipment_needed=False
        )

        db.session.add_all([
            workout,
            exercise
        ])
        db.session.commit()

        with pytest.raises(ValueError):

            workout_exercise = WorkoutExercise(
                workout=workout,
                exercise=exercise,
                reps=-10
            )

            db.session.add(workout_exercise)
            db.session.commit()