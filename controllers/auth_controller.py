from flask import Blueprint, request, jsonify
from database import load_json, save_json
from models import User

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")

USERS_FILE = "users.json"

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    users = load_json(USERS_FILE)
    
    if any(u["email"] == data["email"] for u in users):
        return jsonify({"error": "Email already exists"}), 400

    user = User(data["name"], data["email"], data["password"])
    users.append(user.to_dict())
    save_json(USERS_FILE, users)
    return jsonify({"message": "User registered successfully!"})

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    users = load_json(USERS_FILE)

    user = next((u for u in users if u["email"]==data["email"] and u["password"]==data["password"]), None)
    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    return jsonify({"message": "Login successful!", "user": {"name": user["name"], "email": user["email"]}})
