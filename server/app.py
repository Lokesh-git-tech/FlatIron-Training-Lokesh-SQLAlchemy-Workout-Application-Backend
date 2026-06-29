from flask import Flask, request, jsonify
from flask_migrate import Migrate
from datetime import datetime

try:
    from server.models import *
    from server.schemas import *
except ImportError:
    from models import *
    from schemas import *

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

migrate = Migrate(app, db)

db.init_app(app)


# -------------------------------------------------
# Home
# -------------------------------------------------

@app.route("/")
def index():
    return "Workout Tracker API"


# -------------------------------------------------
# Workout Endpoints
# -------------------------------------------------

@app.route("/workouts", methods=["GET"])
def get_workouts():

    workouts = Workout.query.all()

    return workouts_schema.dump(workouts), 200


@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):

    workout = Workout.query.get(id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    return workout_schema.dump(workout), 200


@app.route("/workouts", methods=["POST"])
def create_workout():

    data = request.get_json()

    try:

        workout = Workout(
            date=datetime.strptime(
                data["date"],
                "%Y-%m-%d"
            ).date(),
            duration_minutes=data["duration_minutes"],
            notes=data.get("notes")
        )

        db.session.add(workout)
        db.session.commit()

        return workout_schema.dump(workout), 201

    except Exception as e:

        db.session.rollback()

        return jsonify({"error": str(e)}), 400


@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):

    workout = Workout.query.get(id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    db.session.delete(workout)
    db.session.commit()

    return jsonify({"message": "Workout deleted"}), 200


# -------------------------------------------------
# Exercise Endpoints
# -------------------------------------------------

@app.route("/exercises", methods=["GET"])
def get_exercises():

    exercises = Exercise.query.all()

    return exercises_schema.dump(exercises), 200


@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):

    exercise = Exercise.query.get(id)

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    return exercise_schema.dump(exercise), 200


@app.route("/exercises", methods=["POST"])
def create_exercise():

    data = request.get_json()

    try:

        exercise = Exercise(
            name=data["name"],
            category=data["category"],
            equipment_needed=data["equipment_needed"]
        )

        db.session.add(exercise)
        db.session.commit()

        return exercise_schema.dump(exercise), 201

    except Exception as e:

        db.session.rollback()

        return jsonify({"error": str(e)}), 400


@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):

    exercise = Exercise.query.get(id)

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    db.session.delete(exercise)
    db.session.commit()

    return jsonify({"message": "Exercise deleted"}), 200


# -------------------------------------------------
# Workout Exercise Endpoint
# -------------------------------------------------

@app.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"]
)
def add_exercise_to_workout(workout_id, exercise_id):

    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if workout is None:
        return jsonify({"error": "Workout not found"}), 404

    if exercise is None:
        return jsonify({"error": "Exercise not found"}), 404

    data = request.get_json()

    try:

        workout_exercise = WorkoutExercise(
            workout=workout,
            exercise=exercise,
            reps=data.get("reps"),
            sets=data.get("sets"),
            duration_seconds=data.get("duration_seconds")
        )

        db.session.add(workout_exercise)
        db.session.commit()

        return jsonify({
            "message": "Exercise added to workout"
        }), 201

    except Exception as e:

        db.session.rollback()

        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(port=5555, debug=True)