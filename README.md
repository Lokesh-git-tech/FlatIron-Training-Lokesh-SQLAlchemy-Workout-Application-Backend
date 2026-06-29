# Flask SQLAlchemy Workout Application Backend

## Project Overview

This project is a RESTful backend API built using **Flask**, **SQLAlchemy**, and **Marshmallow** for managing workouts and exercises.

The application allows personal trainers to create workouts, create reusable exercises, and assign exercises to workouts while tracking workout details such as sets, repetitions, and duration. The project demonstrates database design, model relationships, validations, serialization, and REST API development.

---

# Features

* Create, view, and delete workouts
* Create, view, and delete exercises
* Assign exercises to workouts
* Store workout details including:

  * Sets
  * Repetitions
  * Duration
* SQLAlchemy relationships using a join table
* Model-level validations
* Schema-level validations using Marshmallow
* Automatic serialization and deserialization
* Seed file to populate sample data
* Unit tests for models and API endpoints

---

# Technologies Used

* Python 3
* Flask
* Flask SQLAlchemy
* Flask Migrate
* Marshmallow
* Marshmallow SQLAlchemy
* SQLite
* Pytest

---

# Project Structure

```
server/
│
├── app.py
├── models.py
├── schemas.py
├── seed.py
├── instance/
├── migrations/
└── testing/
    ├── conftest.py
    ├── models_test.py
    └── endpoints_test.py
```

---

# Database Models

## Workout

Represents a workout session.

Fields

* id
* date
* duration_minutes
* notes

Relationships

* Has many WorkoutExercises
* Has many Exercises through WorkoutExercises

---

## Exercise

Represents an exercise that can be reused in multiple workouts.

Fields

* id
* name
* category
* equipment_needed

Relationships

* Has many WorkoutExercises
* Has many Workouts through WorkoutExercises

---

## WorkoutExercise

Join table connecting Workouts and Exercises.

Fields

* id
* workout_id
* exercise_id
* reps
* sets
* duration_seconds

Relationships

* Belongs to Workout
* Belongs to Exercise

---

# Database Relationships

Workout

```
Workout
    |
    | One-to-Many
    |
WorkoutExercise
    |
    | Many-to-One
    |
Exercise
```

This creates a many-to-many relationship between Workouts and Exercises.

---

# Table Constraints

The application includes several database constraints.

Examples include:

* Exercise name must be unique.
* Workout date cannot be null.
* Workout duration cannot be null.
* Exercise category cannot be null.
* Foreign keys enforce valid relationships between Workout and Exercise.

---

# Model Validations

Several validations are implemented using SQLAlchemy validators.

Workout

* Duration must be greater than zero.
* Notes cannot exceed 500 characters.

Exercise

* Exercise name cannot be empty.
* Category must be one of:

  * Strength
  * Cardio
  * Flexibility
  * Balance

WorkoutExercise

* Reps cannot be negative.
* Sets cannot be negative.
* Duration cannot be negative.

---

# Schema Validations

Marshmallow schemas are used for serialization and request validation.

Examples include:

* Workout duration must be positive.
* Exercise name is required.
* Category must be valid.
* Nested serialization for relationships.

---

# API Endpoints

## Workouts

### GET /workouts

Returns all workouts.

---

### GET /workouts/<id>

Returns a single workout with its exercises.

---

### POST /workouts

Creates a new workout.

Example JSON

```json
{
  "date": "2026-06-28",
  "duration_minutes": 60,
  "notes": "Upper Body Workout"
}
```

---

### DELETE /workouts/<id>

Deletes a workout and its associated WorkoutExercise records.

---

## Exercises

### GET /exercises

Returns all exercises.

---

### GET /exercises/<id>

Returns one exercise with associated workouts.

---

### POST /exercises

Creates a new exercise.

Example JSON

```json
{
  "name": "Bench Press",
  "category": "Strength",
  "equipment_needed": true
}
```

---

### DELETE /exercises/<id>

Deletes an exercise and associated WorkoutExercise records.

---

## Workout Exercises

### POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises

Adds an exercise to a workout.

Example JSON

```json
{
  "reps": 10,
  "sets": 3,
  "duration_seconds": 60
}
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project directory

```bash
cd <repository-name>
```

Install dependencies

```bash
pipenv install
```

Activate the virtual environment

```bash
pipenv shell
```

Move into the server folder

```bash
cd server
```

---

# Database Setup

Initialize migrations

```bash
flask db init
```

Create migration

```bash
flask db migrate -m "Initial migration"
```

Apply migration

```bash
flask db upgrade
```

---

# Seed the Database

Run

```bash
python seed.py
```

This creates sample workouts, exercises, and workout-exercise relationships.

---

# Running the Application

Start the Flask server

```bash
python app.py
```

or

```bash
flask run
```

The API will be available at

```
http://127.0.0.1:5555
```

---

# Running Tests

Run all tests

```bash
pytest
```

or

```bash
pipenv run pytest
```

---


# Author

Developed as part of the Flask SQLAlchemy Summative Lab by Lokesh Patel.
