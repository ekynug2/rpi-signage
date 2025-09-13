from flask import Flask, request, jsonify
from flask_httpauth import HTTPBasicAuth
from werkzeug.security import generate_password_hash, check_password_hash
import os
from .player import start_vlc, VIDEO_DIR

app = Flask(__name__)
auth = HTTPBasicAuth()

users = {
    "admin": generate_password_hash("raspberry")
}

@auth.verify_password
def verify_password(username, password):
    if username in users and check_password_hash(users.get(username), password):
        return username

@app.route("/api/videos", methods=["GET"])
@auth.login_required
def list_videos():
    return jsonify(os.listdir(VIDEO_DIR))

@app.route("/api/upload", methods=["POST"])
@auth.login_required
def upload_video():
    file = request.files["file"]
    file.save(os.path.join(VIDEO_DIR, file.filename))
    start_vlc()
    return jsonify({"status": "uploaded"}), 201

@app.route("/api/videos/<filename>", methods=["DELETE"])
@auth.login_required
def delete_video(filename):
    path = os.path.join(VIDEO_DIR, filename)
    if os.path.exists(path):
        os.remove(path)
        start_vlc()
        return jsonify({"status": "deleted"})
    return jsonify({"error": "not found"}), 404

@app.route("/api/reload", methods=["POST"])
@auth.login_required
def reload_player():
    start_vlc()
    return jsonify({"status": "reloaded"})

def run_web():
    app.run(host="0.0.0.0", port=5000)