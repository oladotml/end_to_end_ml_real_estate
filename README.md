# Real Estate Price Prediction

An end-to-end machine learning project demonstrating a clean, production-aware workflow for predicting California housing prices.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3-orange)
![Docker](https://img.shields.io/badge/Docker-Ready-blue)

## Overview

This project showcases a complete ML pipeline from data exploration to deployment:

- **Data**: California Housing dataset (20,640 samples, 8 features)
- **Model**: Gradient Boosting Regressor (R² ≈ 0.78)
- **API**: Flask backend with model inference
- **Frontend**: Minimal, responsive prediction interface
- **Tracking**: MLflow experiment logging
- **Deployment**: Docker container ready

## Project Structure

```
end_to_end_ml_real_estate/
├── notebook.ipynb      # ML workflow: EDA → Training → Evaluation
├── main.py             # Flask API server
├── index.html          # Prediction interface
├── model.joblib        # Trained model (generated)
├── requirements.txt    # Python dependencies
├── Dockerfile          # Container configuration
├── README.md           # This file
└── setup.md            # Setup instructions
```

## Quick Start

```bash
# Clone and setup
cd end_to_end_ml_real_estate
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Train the model
jupyter notebook notebook.ipynb
# Run all cells to generate model.joblib

# Start the server
python main.py
# Visit http://localhost:5000
```

## ML Workflow

The Jupyter notebook implements a standard ML pipeline:

| Step | Description |
|------|-------------|
| Data Loading | California Housing dataset via sklearn |
| EDA | Target distribution, correlation heatmap, geographic visualization |
| Data Cleaning | Outlier capping for extreme values |
| Feature Engineering | StandardScaler for normalization |
| Model Training | Gradient Boosting Regressor (100 estimators, depth=5) |
| Evaluation | R², RMSE, residual analysis, feature importance |
| Tracking | MLflow logging of parameters and metrics |
| Persistence | Model saved as `model.joblib` |

### Why Gradient Boosting?

- Strong performance on tabular data
- Handles non-linear relationships
- Interpretable feature importances
- Good baseline without extensive tuning

## API Reference

### `GET /`
Serves the prediction frontend.

### `GET /health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### `POST /predict`
Predict house price from input features.

**Request:**
```json
{
  "MedInc": 8.32,
  "HouseAge": 41,
  "AveRooms": 6.98,
  "AveBedrms": 1.02,
  "Population": 322,
  "AveOccup": 2.56,
  "Latitude": 37.88,
  "Longitude": -122.23
}
```

**Response:**
```json
{
  "prediction": 452300.00,
  "unit": "USD",
  "input_features": { ... }
}
```

### Feature Descriptions

| Feature | Description | Typical Range |
|---------|-------------|---------------|
| MedInc | Median income (in $10,000s) | 0.5 - 15 |
| HouseAge | Median house age | 1 - 52 |
| AveRooms | Average rooms per household | 1 - 15 |
| AveBedrms | Average bedrooms per household | 0.3 - 5 |
| Population | Block group population | 3 - 15000 |
| AveOccup | Average household occupancy | 1 - 10 |
| Latitude | Geographic latitude | 32 - 42 |
| Longitude | Geographic longitude | -124 to -114 |

## MLflow Tracking

The notebook logs experiments to MLflow:

```bash
# View experiments
mlflow ui
# Visit http://localhost:5000
```

Logged metrics:
- `r2_score`: Coefficient of determination
- `rmse`: Root mean squared error

Logged parameters:
- `model_type`, `n_estimators`, `learning_rate`, `max_depth`

## Docker Deployment

```bash
# Build image
docker build -t ml-real-estate .

# Run container
docker run -p 5000:5000 ml-real-estate

# Visit http://localhost:5000
```

The container uses:
- Python 3.11 slim base
- Gunicorn WSGI server (2 workers)
- Non-root user for security
- Built-in health check

## Cloud Deployment

### AWS (EC2/ECS)

1. Push image to ECR:
```bash
aws ecr get-login-password | docker login --username AWS --password-stdin <account>.dkr.ecr.<region>.amazonaws.com
docker tag ml-real-estate:latest <account>.dkr.ecr.<region>.amazonaws.com/ml-real-estate:latest
docker push <account>.dkr.ecr.<region>.amazonaws.com/ml-real-estate:latest
```

2. Deploy to ECS Fargate or EC2 with Application Load Balancer

### Railway / Render

1. Connect GitHub repository
2. Set build command: `docker build -t app .`
3. Set start command: `gunicorn --bind 0.0.0.0:$PORT main:app`
4. Deploy

## Monitoring (Placeholder)

For production deployments, consider:
- **Prometheus/Grafana**: Metrics and dashboards
- **Sentry**: Error tracking
- **CloudWatch/DataDog**: Cloud-native monitoring

## Screenshots (Placeholder)

_Add screenshots of the frontend prediction interface here._

## Demo Video (Placeholder)

_Add a link to a demo video walkthrough._

## License

MIT License - See LICENSE file for details.

---

Built as a portfolio project demonstrating end-to-end ML engineering.
