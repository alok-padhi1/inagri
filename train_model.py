#!/usr/bin/env python3
"""
Model Training Script for InAgri Crop Recommendation System
Trains and saves the optimized RandomForest model
"""

import os
import sys
import logging
import argparse
from pathlib import Path

# Add app directory to path
sys.path.append(str(Path(__file__).parent / "app"))

from models.crop_model import CropRecommendationModel

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser(description='Train InAgri crop recommendation model')
    parser.add_argument('--data-path', default='Crop_recommendation.csv', 
                       help='Path to the training data CSV file')
    parser.add_argument('--model-path', default='models/crop_recommendation_model.pkl',
                       help='Path to save the trained model')
    parser.add_argument('--test-size', type=float, default=0.2,
                       help='Test set size (default: 0.2)')
    parser.add_argument('--random-state', type=int, default=42,
                       help='Random state for reproducibility (default: 42)')
    
    args = parser.parse_args()
    
    try:
        # Check if data file exists
        if not os.path.exists(args.data_path):
            logger.error(f"Data file not found: {args.data_path}")
            sys.exit(1)
        
        # Create models directory if it doesn't exist
        os.makedirs(os.path.dirname(args.model_path), exist_ok=True)
        
        # Initialize model
        logger.info("Initializing crop recommendation model...")
        model = CropRecommendationModel()
        
        # Load data
        logger.info(f"Loading data from {args.data_path}...")
        X, y = model.load_data(args.data_path)
        
        # Train model
        logger.info("Training model...")
        training_info = model.train(X, y, test_size=args.test_size, random_state=args.random_state)
        
        # Print training results
        logger.info("Training completed successfully!")
        logger.info(f"Accuracy: {training_info['accuracy']:.4f}")
        logger.info(f"Training samples: {training_info['n_samples']}")
        logger.info(f"Features: {training_info['n_features']}")
        logger.info(f"Classes: {training_info['n_classes']}")
        
        # Save model
        logger.info(f"Saving model to {args.model_path}...")
        model.save_model(args.model_path)
        
        # Display feature importance
        feature_importance = model.get_feature_importance()
        logger.info("Feature importance:")
        for feature, importance in sorted(feature_importance.items(), key=lambda x: x[1], reverse=True):
            logger.info(f"  {feature}: {importance:.4f}")
        
        logger.info("Model training completed successfully!")
        
    except Exception as e:
        logger.error(f"Error during model training: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()