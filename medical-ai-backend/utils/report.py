# utils/report.py
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
import io

def create_pdf_report(report_path, original_image_path, overlay_image_path, prediction, confidence, meta=None):
    """
    Creates a simple PDF with original image, heatmap overlay, and results.
    """
    c = canvas.Canvas(report_path, pagesize=letter)
    width, height = letter

    c.setFont("Helvetica-Bold", 16)
    c.drawString(40, height - 40, "AI Medical Diagnosis Report")

    c.setFont("Helvetica", 12)
    c.drawString(40, height - 70, f"Prediction: {prediction}")
    c.drawString(40, height - 90, f"Confidence: {confidence*100:.2f}%")
    if meta:
        y = height - 115
        for k, v in meta.items():
            c.drawString(40, y, f"{k}: {v}")
            y -= 18

    # image placements
    try:
        orig = ImageReader(original_image_path)
        overlay = ImageReader(overlay_image_path)
        # left column original, right column overlay
        box_w = (width - 120) / 2
        box_h = box_w * 0.75
        c.drawImage(orig, 40, height - 120 - box_h, width=box_w, height=box_h, preserveAspectRatio=True)
        c.drawImage(overlay, 60 + box_w, height - 120 - box_h, width=box_w, height=box_h, preserveAspectRatio=True)
    except Exception as e:
        c.drawString(40, height - 200, f"(Could not attach images: {e})")

    c.showPage()
    c.save()
    return report_path
