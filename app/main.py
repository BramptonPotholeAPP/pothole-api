from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional, List
from datetime import datetime

app = FastAPI(
    title="Brampton Pothole Detection API",
    description="API for AI-powered pothole monitoring system",
    version="1.0.0"
)

# Enable CORS for GitHub Pages
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://bramptonpotholeapp.github.io", "http://localhost:*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Demo data
DEMO_POTHOLES = [
    {
        "id": "PH-2025-0001",
        "lat": 43.7314,
        "lng": -79.7624,
        "detected_at": "2025-11-10T14:25:00Z",
        "severity": 0.82,
        "estimated_repair_cost_cad": 480,
        "status": "new",
        "source": "iot-camera-queen-st",
        "image_url": "https://bramptonpotholeapp.github.io/pothole-webapp/assets/sample-frame.svg",
        "mask_geojson": None
    },
    {
        "id": "PH-2025-0002",
        "lat": 43.7523,
        "lng": -79.7312,
        "detected_at": "2025-11-11T09:15:00Z",
        "severity": 0.65,
        "estimated_repair_cost_cad": 320,
        "status": "in_progress",
        "source": "dashcam-fleet-012",
        "image_url": "https://bramptonpotholeapp.github.io/pothole-webapp/assets/sample-frame.svg",
        "mask_geojson": None
    },
    {
        "id": "PH-2025-0003",
        "lat": 43.6891,
        "lng": -79.7598,
        "detected_at": "2025-11-12T11:30:00Z",
        "severity": 0.91,
        "estimated_repair_cost_cad": 650,
        "status": "new",
        "source": "iot-camera-main-st",
        "image_url": "https://bramptonpotholeapp.github.io/pothole-webapp/assets/sample-frame.svg",
        "mask_geojson": None
    }
]

@app.get("/")
def root():
    """API root endpoint"""
    return {
        "message": "Brampton Pothole Detection API",
        "version": "1.0.0",
        "endpoints": {
            "list_potholes": "/potholes",
            "get_pothole": "/potholes/{id}",
            "stats": "/stats"
        }
    }

@app.get("/potholes")
def list_potholes(
    status: Optional[str] = None,
    min_severity: Optional[float] = None,
    since: Optional[str] = None
) -> List[dict]:
    """
    List all pothole detections with optional filters
    
    Args:
        status: Filter by status (new, in_progress, completed)
        min_severity: Minimum severity score (0.0-1.0)
        since: ISO format date to filter detections after this date
    """
    results = DEMO_POTHOLES.copy()
    
    if status:
        results = [p for p in results if p["status"] == status]
    
    if min_severity is not None:
        results = [p for p in results if p["severity"] >= min_severity]
    
    if since:
        since_date = datetime.fromisoformat(since.replace('Z', '+00:00'))
        results = [p for p in results if datetime.fromisoformat(p["detected_at"].replace('Z', '+00:00')) >= since_date]
    
    return results

@app.get("/potholes/{pothole_id}")
def get_pothole(pothole_id: str) -> dict:
    """Get detailed information about a specific pothole"""
    for p in DEMO_POTHOLES:
        if p["id"] == pothole_id:
            return p
    return {"error": "Pothole not found"}

@app.get("/stats")
def get_stats() -> dict:
    """Get summary statistics"""
    total = len(DEMO_POTHOLES)
    new_count = sum(1 for p in DEMO_POTHOLES if p["status"] == "new")
    in_progress = sum(1 for p in DEMO_POTHOLES if p["status"] == "in_progress")
    avg_severity = sum(p["severity"] for p in DEMO_POTHOLES) / total if total > 0 else 0
    total_cost = sum(p["estimated_repair_cost_cad"] for p in DEMO_POTHOLES)
    
    return {
        "total_detections": total,
        "new": new_count,
        "in_progress": in_progress,
        "average_severity": round(avg_severity, 2),
        "estimated_total_cost_cad": total_cost
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
