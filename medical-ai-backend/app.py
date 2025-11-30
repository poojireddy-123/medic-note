# app.py
import os
from uuid import uuid4
from flask import Flask, request, jsonify, send_file, abort
from werkzeug.utils import secure_filename
from tensorflow.keras.models import load_model
import numpy as np

from utils.preprocess import preprocess_pil_image_pil_or_path
from utils.gradcam import make_gradcam_heatmap, save_and_overlay_heatmap
from utils.report import create_pdf_report

UPLOAD_DIR = "uploads"
RESULTS_DIR = "results"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "bmp", "tif", "tiff"}

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024  # 20MB limit

# Load model once on startup
MODEL_PATH = os.path.join("model", "model.h5")
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Place your trained Keras model at {MODEL_PATH}")

model = load_model(MODEL_PATH)
# Provide your class names in correct order
CLASS_NAMES = ["Normal", "Pneumonia"]  # Change to match your model

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "model_loaded": True})

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/predict", methods=["POST"])
def predict():
    """
    Expects form-data with 'image' file field.
    Returns JSON with prediction, confidence, report_id (uuid), and paths to results.
    """
    if "image" not in request.files:
        return jsonify({"error": "No image file part in request"}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400
    if not allowed_file(file.filename):
        return jsonify({"error": "Unsupported file extension"}), 400

    filename = secure_filename(file.filename)
    uid = str(uuid4())
    saved_name = f"{uid}_{filename}"
    saved_path = os.path.join(UPLOAD_DIR, saved_name)
    file.save(saved_path)

    # Preprocess
    try:
        img_array = preprocess_pil_image_pil_or_path(saved_path, target_size=(224, 224))
    except Exception as e:
        return jsonify({"error": f"Preprocess failed: {e}"}), 500

    # Predict
    preds = model.predict(img_array)
    if preds.ndim == 2 and preds.shape[1] > 1:
        # multi-class probabilities
        pred_idx = int(np.argmax(preds[0]))
        confidence = float(preds[0][pred_idx])
    else:
        # binary or single output - adapt as needed
        if preds.shape[-1] == 1:
            prob = float(preds[0][0])
            pred_idx = 1 if prob >= 0.5 else 0
            confidence = prob if pred_idx == 1 else 1 - prob
        else:
            pred_idx = int(np.argmax(preds[0]))
            confidence = float(preds[0][pred_idx])

    prediction_label = CLASS_NAMES[pred_idx] if pred_idx < len(CLASS_NAMES) else str(pred_idx)

    # Grad-CAM
    try:
        heatmap = make_gradcam_heatmap(img_array, model, last_conv_layer_name=None, pred_index=pred_idx)
        overlay_path = os.path.join(RESULTS_DIR, f"{uid}_overlay.png")
        save_and_overlay_heatmap(saved_path, heatmap, overlay_path, alpha=0.45)
    except Exception as e:
        overlay_path = None
        print("Grad-CAM failed:", e)

    # Generate PDF report
    report_path = os.path.join(RESULTS_DIR, f"{uid}_report.pdf")
    try:
        create_pdf_report(report_path, saved_path, overlay_path if overlay_path else saved_path,
                          prediction_label, confidence, meta={"request_id": uid})
    except Exception as e:
        print("Report generation failed:", e)
        report_path = None

    response = {
        "request_id": uid,
        "prediction": prediction_label,
        "confidence": confidence,
        "overlay_image": overlay_path,
        "report": report_path
    }
    return jsonify(response), 200

@app.route("/download/report/<request_id>", methods=["GET"])
def download_report(request_id):
    # Find file in results directory
    for fname in os.listdir(RESULTS_DIR):
        if fname.startswith(request_id) and fname.endswith(".pdf"):
            return send_file(os.path.join(RESULTS_DIR, fname), as_attachment=True)
    abort(404)

@app.route("/download/overlay/<request_id>", methods=["GET"])
def download_overlay(request_id):
    for fname in os.listdir(RESULTS_DIR):
        if fname.startswith(request_id) and (fname.endswith(".png") or fname.endswith(".jpg")):
            return send_file(os.path.join(RESULTS_DIR, fname), as_attachment=True)
    abort(404)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
