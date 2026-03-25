from fastapi import FastAPI
from pydantic import BaseModel
from audit import init_db, log_event, get_logs
from detector import analyze_event
from datetime import datetime

app = FastAPI()

class EventInput(BaseModel):
    user: str
    action: str
    entities: list
    hour: int = None

@app.on_event("startup")
def startup():
    init_db()

@app.post("/analyze")
def analyze(evt: EventInput):
    hour = evt.hour if evt.hour is not None else datetime.now().hour
    result = analyze_event(evt.user, evt.action, evt.entities, hour)
    
    log_event(
        user    = evt.user,
        action  = evt.action,
        entity  = ", ".join(evt.entities),
        flagged = result.get("flagged", False),
        reason  = result.get("reason", "")
    )
    
    return {
        "user":       evt.user,
        "action":     evt.action,
        "flagged":    result.get("flagged", False),
        "risk_score": result.get("risk_score", 0.0),
        "reason":     result.get("reason", "")
    }

@app.get("/logs")
def logs():
    return get_logs()

@app.get("/health")
def health():
    return {"status": "ok"}