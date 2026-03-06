from fastapi import FastAPI
from generate_report import generate_report

app = FastAPI()

@app.post("/process-alert")
def process_alert(student_id: int, alert_type: str, risk_score: int):
    
    generate_report(student_id, alert_type, risk_score)

    return {"message": "Report generated successfully"}