from marshmallow import Schema, fields, validate, validates_schema, ValidationError

# -----------------------------
# WorkoutExercise Schema
# -----------------------------
class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)

    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)

    reps = fields.Int(allow_none=True)
    sets = fields.Int(allow_none=True)
    duration_seconds = fields.Int(allow_none=True)

    @validates_schema
    def validate_workout_exercise(self, data, **kwargs):

        if data.get("sets") is not None and data["sets"] <= 0:
            raise ValidationError("Sets must be greater than 0.")

        if data.get("reps") is not None and data["reps"] <= 0:
            raise ValidationError("Reps must be greater than 0.")

        if data.get("duration_seconds") is not None and data["duration_seconds"] <= 0:
            raise ValidationError("Duration must be greater than 0.")

        # At least reps or duration should be given
        if data.get("reps") is None and data.get("duration_seconds") is None:
            raise ValidationError(
                "Provide either reps or duration_seconds."
            )


# -----------------------------
# Exercise Schema
# -----------------------------
class ExerciseSchema(Schema):

    id = fields.Int(dump_only=True)

    name = fields.Str(
        required=True,
        validate=validate.Length(min=2, max=50)
    )

    category = fields.Str(required=True)

    equipment_needed = fields.Bool(required=True)

    workout_exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True,
        dump_only=True
    )

    @validates_schema
    def validate_category(self, data, **kwargs):

        categories = [
            "Strength",
            "Cardio",
            "Flexibility",
            "Balance"
        ]

        if data["category"] not in categories:
            raise ValidationError(
                "Category must be Strength, Cardio, Flexibility or Balance."
            )


# -----------------------------
# Workout Schema
# -----------------------------
class WorkoutSchema(Schema):

    id = fields.Int(dump_only=True)

    date = fields.Date(required=True)

    duration_minutes = fields.Int(required=True)

    notes = fields.Str(
        allow_none=True,
        validate=validate.Length(max=500)
    )

    workout_exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True,
        dump_only=True
    )

    @validates_schema
    def validate_duration(self, data, **kwargs):

        if data["duration_minutes"] <= 0:
            raise ValidationError(
                "Workout duration must be greater than zero."
            )


# -----------------------------
# Schema Objects
# -----------------------------

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)