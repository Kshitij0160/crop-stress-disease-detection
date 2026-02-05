import os
import json
import numpy as np
from flask import Flask, request, jsonify
from flask_cors import CORS

import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from PIL import Image

from disease_knowledge.disease_info import DISEASE_INFO

# =========================
# Flask App Setup
# =========================
app = Flask(__name__)
CORS(app)

print(">>> app.py started")

# =========================
# Load Model
# =========================
MODEL_PATH = "model/disease_model.h5"
model = load_model(MODEL_PATH)

# =========================
# Load Class Names (LIST)
# =========================
with open("class_names.json", "r") as f:
    CLASS_NAMES = json.load(f)

print(">>> Loaded", len(CLASS_NAMES), "class names")

# =========================
# Image Preprocessing
# =========================
def preprocess_image(img_path):
    img = Image.open(img_path).convert("RGB")
    img = img.resize((224, 224))
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

# =========================
# Predict Route (NO SILENT FAILS)
# =========================
@app.route("/predict", methods=["POST"])
def predict():
    print(">>> /predict HIT")

    if "image" not in request.files:
        return jsonify({"error": "No image provided"}), 400

    img_file = request.files["image"]
    img_path = "temp.jpg"
    img_file.save(img_path)

    print(">>> Image received:", img_file.filename)

    img_tensor = preprocess_image(img_path)
    print(">>> Image preprocessed")

    preds = model.predict(img_tensor)
    print(">>> Prediction done")

    predicted_index = int(np.argmax(preds))
    confidence = float(np.max(preds) * 100)

    print(">>> PREDICTED INDEX:", predicted_index)

    # 🔥 CRITICAL LINE
    predicted_class = CLASS_NAMES[predicted_index]

    print(">>> PREDICTED CLASS (RAW):", repr(predicted_class))

    # 🔥 SHOW FIRST KEYS FOR COMPARISON
    print(">>> FIRST 10 DISEASE_INFO KEYS:")
    for k in list(DISEASE_INFO.keys())[:10]:
        print("   ", repr(k))

    # 🔥 HARD FAIL IF NOT FOUND (NO DEFAULT FALLBACK)
    if predicted_class not in DISEASE_INFO:
        raise Exception(
            f"CLASS NAME NOT FOUND IN DISEASE_INFO → {predicted_class}"
        )

    disease_data = DISEASE_INFO[predicted_class]

    os.remove(img_path)

    return jsonify({
        "plant": disease_data["plant"],
        "status": disease_data["disease"],
        "confidence": confidence,
        "treatment": disease_data
    })

# =========================
# Run Server
# =========================
if __name__ == "__main__":
    app.run(debug=True)
