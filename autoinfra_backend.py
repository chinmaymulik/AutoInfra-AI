# autoinfra_backend.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import random
import time

app = FastAPI(title="AutoInfra AI Backend", version="1.0")

class DeployRequest(BaseModel):
    project_name: str
    region: str
    infra_type: str
    cpu: Optional[int] = 2
    memory: Optional[int] = 4096

class DeployResponse(BaseModel):
    id: str
    status: str
    message: str
    url: Optional[str] = None

class InfraLog(BaseModel):
    id: str
    timestamp: float
    message: str
    level: str

DEPLOYMENTS = {}
LOGS = {}

@app.get("/")
def root():
    return {"message": "AutoInfra AI Backend is running successfully 🚀"}

@app.post("/deploy", response_model=DeployResponse)
def deploy_infra(req: DeployRequest):
    deploy_id = f"deploy-{random.randint(1000, 9999)}"
    DEPLOYMENTS[deploy_id] = {"status": "running", "details": req.dict()}
    LOGS[deploy_id] = []
    LOGS[deploy_id].append({"timestamp": time.time(), "message": f"Starting deployment for {req.project_name}", "level": "info"})
    return DeployResponse(
        id=deploy_id,
        status="running",
        message=f"Deployment started for project {req.project_name}",
        url=f"https://autoinfra.simulated.{req.region}.cloud/{deploy_id}"
    )

@app.get("/status/{deploy_id}")
def get_status(deploy_id: str):
    if deploy_id not in DEPLOYMENTS:
        raise HTTPException(status_code=404, detail="Deployment not found")
    return {"id": deploy_id, "status": DEPLOYMENTS[deploy_id]["status"]}

@app.get("/logs/{deploy_id}", response_model=List[InfraLog])
def get_logs(deploy_id: str):
    if deploy_id not in LOGS:
        raise HTTPException(status_code=404, detail="Logs not found")
    return LOGS[deploy_id]

@app.post("/simulate_progress/{deploy_id}")
def simulate_progress(deploy_id: str):
    if deploy_id not in DEPLOYMENTS:
        raise HTTPException(status_code=404, detail="Deployment not found")
    DEPLOYMENTS[deploy_id]["status"] = random.choice(["running", "completed", "failed"])
    LOGS[deploy_id].append({
        "timestamp": time.time(),
        "message": f"Status updated to {DEPLOYMENTS[deploy_id]['status']}",
        "level": "info"
    })
    return {"id": deploy_id, "status": DEPLOYMENTS[deploy_id]["status"]}
