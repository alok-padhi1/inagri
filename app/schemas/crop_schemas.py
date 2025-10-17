"""
Pydantic schemas for crop recommendation API
"""

from pydantic import BaseModel, Field, validator
from typing import List, Optional, Dict
from enum import Enum

class CropRecommendationRequest(BaseModel):
    """Request schema for crop recommendation"""
    nitrogen: float = Field(..., ge=0, le=200, description="Nitrogen content (0-200)")
    phosphorus: float = Field(..., ge=0, le=200, description="Phosphorus content (0-200)")
    potassium: float = Field(..., ge=0, le=200, description="Potassium content (0-200)")
    temperature: float = Field(..., ge=0, le=50, description="Temperature in Celsius (0-50)")
    humidity: float = Field(..., ge=0, le=100, description="Humidity percentage (0-100)")
    ph: float = Field(..., ge=0, le=14, description="Soil pH (0-14)")
    rainfall: float = Field(..., ge=0, le=1000, description="Rainfall in mm (0-1000)")
    
    @validator('ph')
    def validate_ph(cls, v):
        if not (0 <= v <= 14):
            raise ValueError('pH must be between 0 and 14')
        return v
    
    @validator('temperature')
    def validate_temperature(cls, v):
        if not (0 <= v <= 50):
            raise ValueError('Temperature must be between 0 and 50°C')
        return v

class CropRecommendation(BaseModel):
    """Individual crop recommendation"""
    crop: str
    probability: float
    confidence: str

class CropRecommendationResponse(BaseModel):
    """Response schema for crop recommendation"""
    recommendations: List[CropRecommendation]
    top_crop: str
    top_confidence: str
    input_features: Dict[str, float]

class ProfitEstimate(BaseModel):
    """Profit estimate for a crop"""
    crop: str
    cost_per_acre: str
    yield_kg: str
    market_price_per_kg: str
    revenue: str
    net_profit: str
    profit_margin: str

class CropRotation(BaseModel):
    """Crop rotation recommendation"""
    current_crop: str
    recommended_next_crops: str

class DetailedRecommendationResponse(BaseModel):
    """Detailed response with profit and rotation data"""
    recommendations: List[CropRecommendation]
    profit_estimates: List[ProfitEstimate]
    crop_rotations: List[CropRotation]
    top_crop: str
    top_confidence: str

class ModelInfo(BaseModel):
    """Model information"""
    is_trained: bool
    accuracy: Optional[float] = None
    n_samples: Optional[int] = None
    n_features: Optional[int] = None
    n_classes: Optional[int] = None
    feature_importance: Optional[Dict[str, float]] = None

class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    model_loaded: bool
    version: str = "1.0.0"

class ErrorResponse(BaseModel):
    """Error response"""
    error: str
    detail: Optional[str] = None
    status_code: int