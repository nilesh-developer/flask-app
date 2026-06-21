import os
from flask import Flask, Blueprint, request, jsonify, current_app
from app.models import Image
from app import db
from werkzeug.utils import secure_filename

upload_bp = Blueprint("upload", __name__)

@upload_bp.route("/upload", methods=["POST"])
def upload_image():
    if 'image' not in request.files:
        return {"error": "No file part"}, 400
    
    file = request.files["image"]

    if file.filename == "":
        return {"error": "No selected file"}, 400
    
    filename = secure_filename(file.filename)
    save_path = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)

    file.save(save_path)

    new_image = Image(url = save_path)
    db.session.add(new_image)
    db.session.commit()

    return {
        "message": "Image uploaded sucessfully",
        "file": save_path
    }