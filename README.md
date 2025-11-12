# Brampton Pothole Detection API

FastAPI backend for the Brampton pothole detection system.

## Features

- RESTful API for pothole detection data
- CORS enabled for GitHub Pages frontend
- Filter by status, severity, and date
- Summary statistics endpoint
- Demo data included for testing

## Endpoints

### `GET /`
API root with version and endpoint information

### `GET /potholes`
List all pothole detections with optional filters:
- `status`: Filter by status (new, in_progress, completed)
- `min_severity`: Minimum severity score (0.0-1.0)
- `since`: ISO format date to filter detections after this date

Example: `/potholes?status=new&min_severity=0.7`

### `GET /potholes/{id}`
Get detailed information about a specific pothole

### `GET /stats`
Get summary statistics:
- Total detections
- Count by status
- Average severity
- Estimated total cost

## Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
python app/main.py

# Or use uvicorn directly
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## Deployment

Deploy to your preferred cloud platform:

### Fly.io
```bash
fly launch
fly deploy
```

### Render
1. Connect your GitHub repository
2. Select "Web Service"
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

### Google Cloud Run
```bash
gcloud run deploy pothole-api --source .
```

## Connecting to Frontend

After deployment, update `config/config.json` in the web app:

```json
{
  "API_BASE_URL": "https://your-api-host.com",
  "MAP_TILE_URL": "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
}
```

## Data Model

Each pothole detection includes:
- `id`: Unique identifier
- `lat`, `lng`: GPS coordinates
- `detected_at`: ISO timestamp
- `severity`: 0.0-1.0 confidence score
- `estimated_repair_cost_cad`: Estimated cost in CAD
- `status`: new, in_progress, or completed
- `source`: Camera/sensor identifier
- `image_url`: URL to detection frame
- `mask_geojson`: Optional segmentation mask

## Future Enhancements

- Database integration (PostgreSQL/MongoDB)
- Authentication and authorization
- Real-time WebSocket updates
- File upload for detection images
- Integration with cloud AI/ML services
- Webhook notifications for new detections
