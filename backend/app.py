from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime, timezone
import os
import uuid

app = Flask(__name__)

# Configuration
app.config["JSON_SORT_KEYS"] = False

# Allow frontend requests.
# Requests origins to your actual frontend domain in production.
CORS(app)

# In-memory task storage for demonstration.
# Data will reset whenever the application restarts.
tasks = {}

#-------------------------
# HOME ENDPOINT
#-------------------------

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": "Flask Backend API",
        "message": "Flask backend is running successfully!",
        "status": "success",
        "version": "1.0.0",
        "environment": os.getenv("APP_ENV", "development"),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200

#-------------------------
# HEALTH CHECK
#-------------------------

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "flask-backend",
        "port": 5000
    }), 200

#-------------------------
# APPLICATION INFORMATION
#-------------------------

@app.route("/api/info", methods=["GET"])
def info():
    return jsonify({
        "application": "Flask + Express Deployment Project",
        "backend": "Python Flask",
        "frontend": "Node.js Express",
        "deployment_options": [
            "Single EC2 Instance",
            "Separate EC2 Instances",
            "Docker with AWS ECR and ECS"
        ],
        "backend_port": 5000
    }), 200

#--------------------------
# GET ALL TASKS
#--------------------------

@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify({
        "status": "success",
        "count": len(tasks),
        "tasks": list(tasks.values())
    }), 200

#--------------------------
# CREATE TASK
#--------------------------

@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "status": "error",
            "message": "Request body must contain valid JSON"
        }), 400

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return jsonify({
            "status": "error",
            "message": "Task title is required"
        }), 400

    task_id = str(uuid.uuid4())

    task = {
        "id": task_id,
        "title": title.strip(),
        "completed": False,
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    tasks[task_id] = task

    return jsonify({
        "status": "success",
        "message": "Task created successfully",
        "task": task
    }), 201

#---------------------
# GET A SINGLE TASK
#---------------------

@app.route("/api/tasks/<task_id>", methods=["GET"])
def get_task(task_id):
    task = tasks.get(task_id)

    if not task:
        return jsonify({
            "status": "error",
            "message": "Task not found"
        }), 404

    return jsonify({
        "status": "success",
        "task": task
    }), 200

#----------------------
# UPDATE TASK
#----------------------

@app.route("/api/tasks/<task_id>", methods=["PUT"])
def update_task(task_id):
    task = tasks.get(task_id)

    if not task:
        return jsonify({
            "status": "error",
            "message": "Task not found"
        }), 404

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "status": "error",
            "message": "Request body must contain valid JSON"
        }), 400

    if "title" in data:
        if not isinstance(data["title"], str) or not data ["title"].strip():
            return jsonify({
                "status": "error",
                "message": "Task title cannot be empty"
            }), 400

        task["title"] = data["title"].strip()

    if "completed" in data:
        if not isinstance(data["completed"], bool):
            return jsonify({
                "status": "error",
                "message": "Completed must be true or false"
            }), 400

        task["completed"] = data["completed"]

    return jsonify({
        "status": "success",
        "message": "Task updated successfully",
        "task": task
    }), 200

#--------------------
# DELETE TASK
#--------------------

@app.route("/api/tasks/<task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = tasks.pop(task_id, None)

    if not task:
        return jsonify({
            "status": "error",
            "message": "Task not found"
        }), 404

    return jsonify({
        "status": "success",
        "message": "Task deleted successfully",
        "task": task
    }), 200

#--------------------
# ERROR HANDLERS
#--------------------

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "status": "error",
        "message": "Endpoint not found"
    }), 404

@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({
        "status": "error",
        "message": "HTTP method not allowed"
    }), 405

@app.errorhandler(500)
def internal_server_error(error):
    return jsonify({
        "status": "error",
        "message": "internal server error"
    }), 500

#-------------------
# APPLICATION START
#-------------------

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        debug=os.getenv("FLASK_DEBUG", "false").lower() == "true"
    )
    