#!/usr/bin/env python3

from app import app
from models import db, Workout, Exercise, WorkoutExercise
from datetime import date

with app.app_context():

    # -----------------------------
    # Clear existing data
    # -----------------------------

    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    db.session.commit()

    # -----------------------------
    # Create Exercises
    # -----------------------------

    pushups = Exercise(
        name="Push Ups",
        category="Strength",
        equipment_needed=False
    )

    running = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed=False
    )

    squats = Exercise(
        name="Squats",
        category="Strength",
        equipment_needed=False
    )

    yoga = Exercise(
        name="Yoga Stretch",
        category="Flexibility",
        equipment_needed=False
    )

    db.session.add_all([
        pushups,
        running,
        squats,
        yoga
    ])

    db.session.commit()

    # -----------------------------
    # Create Workouts
    # -----------------------------

    workout1 = Workout(
        date=date(2026, 6, 28),
        duration_minutes=60,
        notes="Upper body workout"
    )

    workout2 = Workout(
        date=date(2026, 6, 29),
        duration_minutes=45,
        notes="Morning cardio session"
    )

    db.session.add_all([
        workout1,
        workout2
    ])

    db.session.commit()

    # -----------------------------
    # Create Workout Exercises
    # -----------------------------

    we1 = WorkoutExercise(
        workout=workout1,
        exercise=pushups,
        reps=15,
        sets=4,
        duration_seconds=None
    )

    we2 = WorkoutExercise(
        workout=workout1,
        exercise=squats,
        reps=12,
        sets=4,
        duration_seconds=None
    )

    we3 = WorkoutExercise(
        workout=workout2,
        exercise=running,
        reps=None,
        sets=None,
        duration_seconds=1800
    )

    we4 = WorkoutExercise(
        workout=workout2,
        exercise=yoga,
        reps=None,
        sets=None,
        duration_seconds=900
    )

    db.session.add_all([
        we1,
        we2,
        we3,
        we4
    ])

    db.session.commit()

    print("Database seeded successfully!")