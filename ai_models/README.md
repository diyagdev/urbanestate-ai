# AI Models Directory

This directory contains machine learning models and AI-related functionality for UrbanEstate AI.

## Structure

```
ai_models/
├── __init__.py
├── property_price_prediction.py
├── recommendation_engine.py
├── market_analysis.py
├── image_classification.py
├── data_preprocessing.py
├── model_training.py
├── api_endpoints.py
└── requirements.txt
```

## Models Overview

### 1. Property Price Prediction
- **File**: `property_price_prediction.py`
- **Purpose**: Predict property prices based on features
- **Algorithm**: Random Forest / XGBoost
- **Features**: Location, size, amenities, market trends

### 2. Recommendation Engine
- **File**: `recommendation_engine.py`
- **Purpose**: Personalized property recommendations
- **Algorithm**: Collaborative filtering + Content-based filtering
- **Features**: User preferences, browsing history, similar users

### 3. Market Analysis
- **File**: `market_analysis.py`
- **Purpose**: Real estate market trend analysis
- **Algorithm**: Time series forecasting
- **Features**: Historical prices, economic indicators

### 4. Image Classification
- **File**: `image_classification.py`
- **Purpose**: Property image categorization and feature extraction
- **Algorithm**: CNN (Convolutional Neural Network)
- **Features**: Room detection, quality assessment, style classification

## Usage

```python
from ai_models.property_price_prediction import PricePredictor
from ai_models.recommendation_engine import RecommendationEngine

# Initialize models
price_predictor = PricePredictor()
recommendation_engine = RecommendationEngine()

# Predict property price
predicted_price = price_predictor.predict(property_features)

# Get recommendations
recommendations = recommendation_engine.get_recommendations(user_id)
```

## Model Training

Models are trained using historical property data and updated regularly to maintain accuracy.

## API Integration

AI models are exposed through Flask API endpoints for frontend integration.
