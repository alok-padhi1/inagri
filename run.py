#!/usr/bin/env python3
"""
InAgri - Smart Crop Recommendation System
Main entry point for running the application
"""

import os
import sys
import uvicorn
from pathlib import Path

# Add app directory to path
sys.path.append(str(Path(__file__).parent / "app"))

def main():
    """Main function to run the InAgri application"""
    
    # Check if model exists, if not train one
    model_path = os.getenv("MODEL_PATH", "models/crop_recommendation_model.pkl")
    data_path = os.getenv("DATA_PATH", "Crop_recommendation.csv")
    
    if not os.path.exists(model_path):
        print("No trained model found. Training new model...")
        from train_model import main as train_main
        sys.argv = ['train_model.py', '--data-path', data_path, '--model-path', model_path]
        train_main()
    
    # Run the application
    print("Starting InAgri Crop Recommendation System...")
    print("API Documentation: http://localhost:8000/docs")
    print("Frontend: http://localhost:8000")
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    main()