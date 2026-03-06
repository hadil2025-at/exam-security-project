
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from datetime import datetime


def generate_report(student_id, alert_type, risk_score):

    file_name = f"report_{student_id}.pdf"

    c = canvas.Canvas(file_name, pagesize=letter)

    c.drawString(100, 750, "Exam Security Report")
    c.drawString(100, 700, f"Student ID: {student_id}")
    c.drawString(100, 680, f"Alert Type: {alert_type}")
    c.drawString(100, 660, f"Risk Score: {risk_score}")

    now = datetime.now()
    c.drawString(100, 640, f"Date: {now}")

    c.drawString(100, 600, "Action Taken: Suspicious activity detected")

    c.save()

    print("Report generated:", file_name)



generate_report(12, "Multiple Faces Detected", 80)