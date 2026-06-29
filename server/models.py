from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy.ext.associationproxy import association_proxy

from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from marshmallow import fields, validates as schema_validates, ValidationError

db = SQLAlchemy()


# =====================================================
# WorkoutExercise Model
# =====================================================

class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)

    workout_id = db.Column(
        db.Integer,
        db.ForeignKey("workouts.id"),
        nullable=False
    )

    exercise_id = db.Column(
        db.Integer,
        db.ForeignKey("exercises.id"),
        nullable=False
    )

    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    workout = db.relationship(
        "Workout",
        back_populates="workout_exercises"
    )

    exercise = db.relationship(
        "Exercise",
        back_populates="workout_exercises"
    )

    @validates("reps", "sets", "duration_seconds")
    def validate_numbers(self, key, value):

        if value is not None and value < 0:
            raise ValueError(f"{key} cannot be negative")

        return value

    def __repr__(self):
        return f"<WorkoutExercise {self.id}>"


# =====================================================
# Workout Model
# =====================================================

class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)

    date = db.Column(
        db.Date,
        nullable=False
    )

    duration_minutes = db.Column(
        db.Integer,
        nullable=False
    )

    notes = db.Column(db.Text)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan"
    )

    exercises = association_proxy(
        "workout_exercises",
        "exercise"
    )

    @validates("duration_minutes")
    def validate_duration(self, key, value):

        if value <= 0:
            raise ValueError("Duration must be greater than zero")

        return value

    @validates("notes")
    def validate_notes(self, key, value):

        if value and len(value) > 500:
            raise ValueError("Notes cannot exceed 500 characters")

        return value

    def __repr__(self):
        return f"<Workout {self.id}>"


# =====================================================
# Exercise Model
# =====================================================

class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String,
        nullable=False,
        unique=True
    )

    category = db.Column(
        db.String,
        nullable=False
    )

    equipment_needed = db.Column(
        db.Boolean,
        nullable=False
    )

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan"
    )

    workouts = association_proxy(
        "workout_exercises",
        "workout"
    )

    @validates("name")
    def validate_name(self, key, value):

        if not value or value.strip() == "":
            raise ValueError("Exercise name is required")

        return value

    @validates("category")
    def validate_category(self, key, value):

        allowed_categories = [
            "Strength",
            "Cardio",
            "Flexibility",
            "Balance"
        ]

        if value not in allowed_categories:
            raise ValueError("Invalid category")

        return value

    def __repr__(self):
        return f"<Exercise {self.id}, {self.name}>"


# =====================================================
# Marshmallow Schemas
# =====================================================

class WorkoutExerciseSchema(SQLAlchemyAutoSchema):

    class Meta:
        model = WorkoutExercise
        load_instance = True
        include_fk = True

    reps = fields.Integer(allow_none=True)
    sets = fields.Integer(allow_none=True)
    duration_seconds = fields.Integer(allow_none=True)

    @schema_validates("reps")
    def validate_reps(self, value):

        if value is not None and value < 0:
            raise ValidationError("Reps cannot be negative.")

    @schema_validates("sets")
    def validate_sets(self, value):

        if value is not None and value < 0:
            raise ValidationError("Sets cannot be negative.")

    @schema_validates("duration_seconds")
    def validate_duration_seconds(self, value):

        if value is not None and value < 0:
            raise ValidationError("Duration cannot be negative.")


class ExerciseSchema(SQLAlchemyAutoSchema):

    class Meta:
        model = Exercise
        load_instance = True

    workout_exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True
    )

    @schema_validates("category")
    def validate_category(self, value):

        allowed = [
            "Strength",
            "Cardio",
            "Flexibility",
            "Balance"
        ]

        if value not in allowed:
            raise ValidationError("Invalid category.")


class WorkoutSchema(SQLAlchemyAutoSchema):

    class Meta:
        model = Workout
        load_instance = True

    workout_exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True
    )

    @schema_validates("duration_minutes")
    def validate_duration(self, value):

        if value <= 0:
            raise ValidationError(
                "Duration must be greater than zero."
            )


# =====================================================
# Schema Objects
# =====================================================

workout_schema = WorkoutSchema()

workouts_schema = WorkoutSchema(many=True)

exercise_schema = ExerciseSchema()

exercises_schema = ExerciseSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()

workout_exercises_schema = WorkoutExerciseSchema(many=True)