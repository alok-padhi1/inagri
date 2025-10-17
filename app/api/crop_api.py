"""
Crop Recommendation API endpoints
"""

from fastapi import APIRouter, HTTPException, Depends, status
from typing import List, Dict
import logging

from ..models.crop_model import CropRecommendationModel
from ..models.profit_estimator import ProfitEstimator
from ..schemas.crop_schemas import (
    CropRecommendationRequest,
    CropRecommendationResponse,
    DetailedRecommendationResponse,
    ModelInfo,
    HealthResponse,
    ErrorResponse
)

logger = logging.getLogger(__name__)

# Initialize router
router = APIRouter(prefix="/api/v1/crops", tags=["crop-recommendation"])

# Global model instances (in production, use dependency injection)
crop_model = CropRecommendationModel()
profit_estimator = ProfitEstimator()

def get_crop_model() -> CropRecommendationModel:
    """Dependency to get crop model instance"""
    return crop_model

def get_profit_estimator() -> ProfitEstimator:
    """Dependency to get profit estimator instance"""
    return profit_estimator

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        model_loaded=crop_model.is_trained
    )

@router.get("/model/info", response_model=ModelInfo)
async def get_model_info(model: CropRecommendationModel = Depends(get_crop_model)):
    """Get model information and statistics"""
    if not model.is_trained:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not trained or loaded"
        )
    
    try:
        feature_importance = model.get_feature_importance()
        return ModelInfo(
            is_trained=model.is_trained,
            feature_importance=feature_importance
        )
    except Exception as e:
        logger.error(f"Error getting model info: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error retrieving model information"
        )

@router.post("/recommend", response_model=CropRecommendationResponse)
async def recommend_crop(
    request: CropRecommendationRequest,
    model: CropRecommendationModel = Depends(get_crop_model)
):
    """Get crop recommendations based on soil and weather conditions"""
    if not model.is_trained:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not trained or loaded"
        )
    
    try:
        # Convert request to feature list
        features = [
            request.nitrogen,
            request.phosphorus,
            request.potassium,
            request.temperature,
            request.humidity,
            request.ph,
            request.rainfall
        ]
        
        # Validate input
        if not model.validate_input(features):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid input parameters"
            )
        
        # Get prediction
        prediction = model.predict(features)
        
        # Prepare response
        input_features = {
            "nitrogen": request.nitrogen,
            "phosphorus": request.phosphorus,
            "potassium": request.potassium,
            "temperature": request.temperature,
            "humidity": request.humidity,
            "ph": request.ph,
            "rainfall": request.rainfall
        }
        
        return CropRecommendationResponse(
            recommendations=prediction['recommendations'],
            top_crop=prediction['top_crop'],
            top_confidence=prediction['top_confidence'],
            input_features=input_features
        )
        
    except ValueError as e:
        logger.warning(f"Validation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error making prediction: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error processing crop recommendation"
        )

@router.post("/recommend/detailed", response_model=DetailedRecommendationResponse)
async def recommend_crop_detailed(
    request: CropRecommendationRequest,
    model: CropRecommendationModel = Depends(get_crop_model),
    estimator: ProfitEstimator = Depends(get_profit_estimator)
):
    """Get detailed crop recommendations with profit estimates and rotation suggestions"""
    if not model.is_trained:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not trained or loaded"
        )
    
    try:
        # Get basic recommendations
        features = [
            request.nitrogen,
            request.phosphorus,
            request.potassium,
            request.temperature,
            request.humidity,
            request.ph,
            request.rainfall
        ]
        
        if not model.validate_input(features):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid input parameters"
            )
        
        prediction = model.predict(features)
        
        # Get crop names for profit and rotation analysis
        crop_names = [rec['crop'] for rec in prediction['recommendations']]
        
        # Get profit estimates
        profit_estimates = estimator.estimate_profit(crop_names)
        
        # Get rotation suggestions
        crop_rotations = estimator.suggest_crop_rotation(crop_names)
        
        return DetailedRecommendationResponse(
            recommendations=prediction['recommendations'],
            profit_estimates=profit_estimates,
            crop_rotations=crop_rotations,
            top_crop=prediction['top_crop'],
            top_confidence=prediction['top_confidence']
        )
        
    except ValueError as e:
        logger.warning(f"Validation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error making detailed prediction: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error processing detailed crop recommendation"
        )

@router.get("/crops/available")
async def get_available_crops(model: CropRecommendationModel = Depends(get_crop_model)):
    """Get list of available crops in the model"""
    if not model.is_trained:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not trained or loaded"
        )
    
    return {
        "crops": model.crop_labels.tolist() if model.crop_labels is not None else [],
        "count": len(model.crop_labels) if model.crop_labels is not None else 0
    }

@router.get("/features")
async def get_feature_info():
    """Get information about input features"""
    return {
        "features": [
            {
                "name": "nitrogen",
                "description": "Nitrogen content in soil",
                "unit": "kg/ha",
                "range": [0, 200]
            },
            {
                "name": "phosphorus", 
                "description": "Phosphorus content in soil",
                "unit": "kg/ha",
                "range": [0, 200]
            },
            {
                "name": "potassium",
                "description": "Potassium content in soil", 
                "unit": "kg/ha",
                "range": [0, 200]
            },
            {
                "name": "temperature",
                "description": "Temperature",
                "unit": "°C",
                "range": [0, 50]
            },
            {
                "name": "humidity",
                "description": "Humidity level",
                "unit": "%",
                "range": [0, 100]
            },
            {
                "name": "ph",
                "description": "Soil pH level",
                "unit": "pH",
                "range": [0, 14]
            },
            {
                "name": "rainfall",
                "description": "Rainfall amount",
                "unit": "mm",
                "range": [0, 1000]
            }
        ]
    }