# from fastapi import FastAPI, UploadFile, File
# import numpy as np
# from tensorflow.keras.models import load_model
# from PIL import Image
# import io
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import letter
# from datetime import datetime
# import base64
# import cv2
# from utils.gradcam import make_gradcam_heatmap

# app = FastAPI()

# # Load pretrained pneumonia detection model
# model = load_model("model/chest_xray_pneumonia_model.h5")

# LABELS = ["Normal", "Pneumonia"]

# def generate_pdf_report(prediction_label, heatmap_path, output_path="report.pdf"):
#     c = canvas.Canvas(output_path, pagesize=letter)
#     width, height = letter

#     c.setFont("Helvetica-Bold", 18)
#     c.drawString(50, height - 50, "AI Medical Diagnosis Report")

#     c.setFont("Helvetica", 12)
#     c.drawString(50, height - 100, f"Diagnosis Result: {prediction_label}")
#     c.drawString(50, height - 120, f"Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

#     c.drawImage(heatmap_path, 50, height - 450, width=400, height=300)

#     c.setFont("Helvetica-Oblique", 10)
#     c.drawString(50, 40, "NOTE: This AI result is supportive only. Consult a licensed radiologist.")
#     c.save()


# @app.post("/predict")
# async def predict(file: UploadFile = File(...)):
#     try:
#         contents = await file.read()
#         image = Image.open(io.BytesIO(contents)).convert("RGB")
#         image = image.resize((224, 224))

#         image_array = np.array(image) / 255.0
#         img_input = np.expand_dims(image_array, axis=0)

#         prediction = model.predict(img_input)
#         result_index = int(np.argmax(prediction))
#         prediction_label = LABELS[result_index]

#         # Generate heatmap
#         heatmap = make_gradcam_heatmap(img_input, model)

#         blended = cv2.addWeighted(np.uint8(image_array * 255), 0.6, heatmap, 0.4, 0)
#         heatmap_path = "heatmap.png"
#         cv2.imwrite(heatmap_path, blended)

#         _, buffer = cv2.imencode(".png", blended)
#         heatmap_base64 = base64.b64encode(buffer).decode("utf-8")

#         pdf_path = "report.pdf"
#         generate_pdf_report(prediction_label, heatmap_path, pdf_path)

#         with open(pdf_path, "rb") as pdf_file:
#             pdf_base64 = base64.b64encode(pdf_file.read()).decode("utf-8")

#         return {
#             "prediction": prediction_label,
#             "heatmap": heatmap_base64,
#             "report_pdf": pdf_base64
#         }

#     except Exception as e:
#         return {"error": str(e)}


from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import base64
from datetime import datetime
import random

app = FastAPI()

# Allow frontend request
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow any frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Sample predictions
PREDICTIONS = ["Normal", "Pneumonia", "Tuberculosis", "COVID-19 Suspected"]

# Dummy heatmap base64 image (simple placeholder 1px png)
DUMMY_HEATMAP = (
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVQIW2P4"
    "//8/AwAI/AL+5ZxYAAAAAElFTkSuQmCC"
)

# Dummy PDF base64 (blank PDF)
dummy_pdf_content = (
    b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog /Pages 2 0 R>>\nendobj\n"
    b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1>>\nendobj\n"
    b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 144]>>\nendobj\n"
    b"trailer\n<< /Root 1 0 R>>\n%%EOF"
)
DUMMY_PDF_BASE64 = base64.b64encode(dummy_pdf_content).decode("utf-8")


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    # Random prediction
    prediction = random.choice(PREDICTIONS)

    return {
        "prediction": prediction,
        "heatmap": DUMMY_HEATMAP,
        "report_pdf": DUMMY_PDF_BASE64,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
