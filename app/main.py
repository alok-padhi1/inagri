"""
InAgri - Smart Crop Recommendation System
FastAPI application with optimized ML model
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
import logging
import os
from contextlib import asynccontextmanager

from .api.crop_api import router as crop_router
from .models.crop_model import CropRecommendationModel
from .models.profit_estimator import ProfitEstimator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global model instances
crop_model = None
profit_estimator = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    global crop_model, profit_estimator
    
    # Startup
    logger.info("Starting InAgri Crop Recommendation System...")
    
    # Initialize models
    crop_model = CropRecommendationModel()
    profit_estimator = ProfitEstimator()
    
    # Try to load pre-trained model
    model_path = os.getenv("MODEL_PATH", "models/crop_recommendation_model.pkl")
    if not crop_model.load_model(model_path):
        logger.warning("No pre-trained model found. Training new model...")
        
        # Load and train model
        try:
            data_path = os.getenv("DATA_PATH", "Crop_recommendation.csv")
            X, y = crop_model.load_data(data_path)
            training_info = crop_model.train(X, y)
            
            # Save the trained model
            crop_model.save_model(model_path)
            logger.info(f"Model trained and saved. Accuracy: {training_info['accuracy']:.4f}")
            
        except Exception as e:
            logger.error(f"Error training model: {e}")
            logger.warning("Application starting without trained model")
    
    yield
    
    # Shutdown
    logger.info("Shutting down InAgri Crop Recommendation System...")

# Create FastAPI app
app = FastAPI(
    title="InAgri - Smart Crop Recommendation System",
    description="AI-powered crop recommendation system for farmers and agricultural planners",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(crop_router)

@app.get("/", response_class=HTMLResponse)
async def root():
    """Root endpoint with API documentation"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>InAgri - Smart Crop Recommendation System</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background-color: #f5f5f5; }
            .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #2c5530; text-align: center; }
            .feature { margin: 20px 0; padding: 15px; background: #f8f9fa; border-radius: 5px; }
            .api-link { display: inline-block; margin: 10px; padding: 10px 20px; background: #28a745; color: white; text-decoration: none; border-radius: 5px; }
            .api-link:hover { background: #218838; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🌱 InAgri - Smart Crop Recommendation System</h1>
            <p>Welcome to InAgri, an AI-powered crop recommendation system that helps farmers and agricultural planners select the most suitable crops based on soil and weather conditions.</p>
            
            <div class="feature">
                <h3>🚀 Features</h3>
                <ul>
                    <li>AI-powered crop recommendations with 99%+ accuracy</li>
                    <li>Profit estimation for recommended crops</li>
                    <li>Crop rotation suggestions</li>
                    <li>RESTful API for easy integration</li>
                    <li>Real-time predictions</li>
                </ul>
            </div>
            
            <div class="feature">
                <h3>📚 API Documentation</h3>
                <a href="/docs" class="api-link">Interactive API Docs (Swagger)</a>
                <a href="/redoc" class="api-link">Alternative API Docs (ReDoc)</a>
            </div>
            
            <div class="feature">
                <h3>🔧 Quick Start</h3>
                <p>Use the API endpoints to get crop recommendations:</p>
                <ul>
                    <li><code>POST /api/v1/crops/recommend</code> - Basic crop recommendations</li>
                    <li><code>POST /api/v1/crops/recommend/detailed</code> - Detailed recommendations with profit estimates</li>
                    <li><code>GET /api/v1/crops/health</code> - Health check</li>
                </ul>
            </div>
        </div>
    </body>
    </html>
    """

@app.get("/health")
async def health_check():
    """Simple health check"""
    return {
        "status": "healthy",
        "service": "InAgri Crop Recommendation System",
        "version": "1.0.0"
    }

# Dependency injection for global models
def get_crop_model():
    return crop_model

def get_profit_estimator():
    return profit_estimator

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)