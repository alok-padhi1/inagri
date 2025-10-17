"""
Crop Recommendation Model
Optimized for production use with FastAPI
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os
from typing import List, Dict, Tuple, Optional
import logging

logger = logging.getLogger(__name__)

class CropRecommendationModel:
    """
    Optimized crop recommendation model for production use
    """
    
    def __init__(self, model_path: Optional[str] = None):
        self.model = None
        self.feature_names = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
        self.crop_labels = None
        self.model_path = model_path or 'models/crop_recommendation_model.pkl'
        self.is_trained = False
        
    def load_data(self, csv_path: str) -> Tuple[pd.DataFrame, pd.Series]:
        """Load and preprocess the crop recommendation dataset"""
        try:
            df = pd.read_csv(csv_path)
            logger.info(f"Loaded dataset with {len(df)} samples")
            
            # Separate features and target
            X = df[self.feature_names]
            y = df['label']
            
            return X, y
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            raise
    
    def train(self, X: pd.DataFrame, y: pd.Series, test_size: float = 0.2, random_state: int = 42) -> Dict:
        """Train the RandomForest model with optimized parameters"""
        try:
            # Split the data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=test_size, random_state=random_state
            )
            
            # Initialize and train the model with optimized parameters
            self.model = RandomForestClassifier(
                n_estimators=100,
                max_depth=10,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=random_state,
                n_jobs=-1  # Use all available cores
            )
            
            self.model.fit(X_train, y_train)
            self.crop_labels = self.model.classes_
            self.is_trained = True
            
            # Evaluate the model
            y_pred = self.model.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            
            logger.info(f"Model trained successfully with accuracy: {accuracy:.4f}")
            
            return {
                'accuracy': accuracy,
                'n_samples': len(X),
                'n_features': len(self.feature_names),
                'n_classes': len(self.crop_labels)
            }
            
        except Exception as e:
            logger.error(f"Error training model: {e}")
            raise
    
    def predict(self, features: List[float]) -> Dict:
        """Make crop recommendation prediction"""
        if not self.is_trained:
            raise ValueError("Model must be trained before making predictions")
        
        try:
            # Validate input
            if len(features) != len(self.feature_names):
                raise ValueError(f"Expected {len(self.feature_names)} features, got {len(features)}")
            
            # Convert to DataFrame
            sample_df = pd.DataFrame([features], columns=self.feature_names)
            
            # Get prediction probabilities
            probs = self.model.predict_proba(sample_df)[0]
            
            # Get top 3 recommendations
            top3_indices = probs.argsort()[-3:][::-1]
            recommendations = []
            
            for idx in top3_indices:
                recommendations.append({
                    'crop': self.crop_labels[idx],
                    'probability': float(probs[idx]),
                    'confidence': f"{probs[idx] * 100:.2f}%"
                })
            
            return {
                'recommendations': recommendations,
                'top_crop': recommendations[0]['crop'],
                'top_confidence': recommendations[0]['confidence']
            }
            
        except Exception as e:
            logger.error(f"Error making prediction: {e}")
            raise
    
    def save_model(self, path: str = None) -> str:
        """Save the trained model"""
        if not self.is_trained:
            raise ValueError("Model must be trained before saving")
        
        save_path = path or self.model_path
        
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        
        # Save model and metadata
        model_data = {
            'model': self.model,
            'feature_names': self.feature_names,
            'crop_labels': self.crop_labels
        }
        
        joblib.dump(model_data, save_path)
        logger.info(f"Model saved to {save_path}")
        
        return save_path
    
    def load_model(self, path: str = None) -> bool:
        """Load a pre-trained model"""
        load_path = path or self.model_path
        
        try:
            if not os.path.exists(load_path):
                logger.warning(f"Model file not found at {load_path}")
                return False
            
            model_data = joblib.load(load_path)
            self.model = model_data['model']
            self.feature_names = model_data['feature_names']
            self.crop_labels = model_data['crop_labels']
            self.is_trained = True
            
            logger.info(f"Model loaded from {load_path}")
            return True
            
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            return False
    
    def get_feature_importance(self) -> Dict[str, float]:
        """Get feature importance scores"""
        if not self.is_trained:
            raise ValueError("Model must be trained before getting feature importance")
        
        importance = self.model.feature_importances_
        return dict(zip(self.feature_names, importance.tolist()))
    
    def validate_input(self, features: List[float]) -> bool:
        """Validate input features"""
        if len(features) != len(self.feature_names):
            return False
        
        # Check for reasonable ranges
        ranges = {
            'N': (0, 200),
            'P': (0, 200), 
            'K': (0, 200),
            'temperature': (0, 50),
            'humidity': (0, 100),
            'ph': (0, 14),
            'rainfall': (0, 1000)
        }
        
        for i, (feature, value) in enumerate(zip(self.feature_names, features)):
            min_val, max_val = ranges[feature]
            if not (min_val <= value <= max_val):
                logger.warning(f"Feature {feature} value {value} outside expected range [{min_val}, {max_val}]")
                return False
        
        return True