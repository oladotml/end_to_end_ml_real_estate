"""
Real Estate Price Prediction API
A minimal Flask backend for serving ML predictions.
"""

import os
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)

MODEL_PATH = os.environ.get('MODEL_PATH', 'model.joblib')
model = None

FEATURE_NAMES = [
    'MedInc', 'HouseAge', 'AveRooms', 'AveBedrms',
    'Population', 'AveOccup', 'Latitude', 'Longitude'
]


def load_model():
    """Load the trained model from disk."""
    global model
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
        print(f"Model loaded from {MODEL_PATH}")
    else:
        print(f"Warning: Model not found at {MODEL_PATH}")
        print("Run the notebook first to train and save the model.")


def validate_input(data):
    """Validate prediction request data."""
    errors = []
    
    for feature in FEATURE_NAMES:
        if feature not in data:
            errors.append(f"Missing required field: {feature}")
        elif not isinstance(data[feature], (int, float)):
            errors.append(f"Field {feature} must be a number")
    
    return errors


@app.route('/')
def index():
    """Serve the frontend."""
    return send_file('index.html')


@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None
    })


@app.route('/predict', methods=['POST'])
def predict():
    """Predict house price from input features."""
    if model is None:
        return jsonify({
            'error': 'MODEL_NOT_LOADED',
            'detail': 'Model is not available. Run the notebook to train and save the model.'
        }), 503
    
    data = request.get_json()
    
    if not data:
        return jsonify({
            'error': 'INVALID_REQUEST',
            'detail': 'Request body must be JSON'
        }), 400
    
    errors = validate_input(data)
    if errors:
        return jsonify({
            'error': 'VALIDATION_ERROR',
            'detail': errors
        }), 400
    
    try:
        features = np.array([[data[f] for f in FEATURE_NAMES]])
        prediction = model.predict(features)[0]
        
        price_in_dollars = prediction * 100000
        
        return jsonify({
            'prediction': round(price_in_dollars, 2),
            'unit': 'USD',
            'input_features': data
        })
    
    except Exception as e:
        return jsonify({
            'error': 'PREDICTION_ERROR',
            'detail': str(e)
        }), 500


if __name__ == '__main__':
    load_model()
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'false').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)
