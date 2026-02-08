# Setup Guide

Step-by-step instructions for running this project locally and in Docker.

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Docker (optional, for containerized deployment)
- Git

## Local Development Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd end_to_end_ml_real_estate
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Notebook

```bash
jupyter notebook notebook.ipynb
```

Execute all cells in order. This will:
- Load and explore the California Housing dataset
- Train the Gradient Boosting model
- Log the experiment to MLflow
- Save `model.joblib` to the project directory

**Important**: The Flask server requires `model.joblib` to exist. Always run the notebook first.

### 5. Start the Flask Server

```bash
python main.py
```

The server starts at `http://localhost:5000`.

### 6. Test the API

**Health check:**
```bash
curl http://localhost:5000/health
```

**Prediction (PowerShell):**
```powershell
$body = @{
    MedInc = 8.32
    HouseAge = 41
    AveRooms = 6.98
    AveBedrms = 1.02
    Population = 322
    AveOccup = 2.56
    Latitude = 37.88
    Longitude = -122.23
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:5000/predict" -Method Post -Body $body -ContentType "application/json"
```

**Prediction (bash/curl):**
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"MedInc": 8.32, "HouseAge": 41, "AveRooms": 6.98, "AveBedrms": 1.02, "Population": 322, "AveOccup": 2.56, "Latitude": 37.88, "Longitude": -122.23}'
```

## Docker Deployment

### 1. Ensure Model Exists

Run the notebook first to generate `model.joblib`.

### 2. Build the Image

```bash
docker build -t ml-real-estate .
```

### 3. Run the Container

```bash
docker run -p 5000:5000 ml-real-estate
```

Visit `http://localhost:5000`.

### 4. Run in Background

```bash
docker run -d -p 5000:5000 --name ml-app ml-real-estate
```

### 5. View Logs

```bash
docker logs ml-app
```

### 6. Stop and Remove

```bash
docker stop ml-app
docker rm ml-app
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `PORT` | 5000 | Server port |
| `MODEL_PATH` | model.joblib | Path to saved model |
| `FLASK_DEBUG` | false | Enable debug mode |

Example:
```bash
PORT=8080 FLASK_DEBUG=true python main.py
```

## MLflow UI

View experiment tracking data:

```bash
mlflow ui
```

Visit `http://localhost:5000` (default MLflow port).

## Common Issues

### "Model not found" error

**Cause**: `model.joblib` doesn't exist.

**Solution**: Run the Jupyter notebook and execute all cells to train and save the model.

### Port already in use

**Cause**: Another process is using port 5000.

**Solution**: Use a different port:
```bash
PORT=8080 python main.py
```

### Module not found errors

**Cause**: Virtual environment not activated or dependencies not installed.

**Solution**:
```bash
# Activate venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Docker build fails

**Cause**: Missing `model.joblib` during build.

**Solution**: Run the notebook to generate the model file before building the Docker image.

### Jupyter kernel not found

**Cause**: Jupyter not using the virtual environment.

**Solution**:
```bash
pip install ipykernel
python -m ipykernel install --user --name=ml-env
```
Then select "ml-env" kernel in Jupyter.

## Project Verification Checklist

- [ ] Virtual environment created and activated
- [ ] Dependencies installed without errors
- [ ] Notebook runs completely without errors
- [ ] `model.joblib` file exists in project root
- [ ] Flask server starts without errors
- [ ] Health endpoint returns `{"status": "healthy"}`
- [ ] Prediction endpoint returns price estimates
- [ ] Frontend loads and submits predictions
- [ ] Docker build completes successfully
- [ ] Docker container runs and serves requests
