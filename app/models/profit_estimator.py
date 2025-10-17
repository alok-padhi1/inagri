"""
Profit Estimation Module
Provides crop profit and rotation recommendations
"""

from typing import Dict, List, Optional
import pandas as pd
import logging

logger = logging.getLogger(__name__)

class ProfitEstimator:
    """
    Handles crop profit estimation and rotation recommendations
    """
    
    def __init__(self):
        self.crop_cost_profit_data = self._initialize_profit_data()
        self.crop_rotation_map = self._initialize_rotation_data()
    
    def _initialize_profit_data(self) -> Dict[str, Dict]:
        """Initialize crop cost and profit data"""
        return {
            'rice': {
                'cost_per_acre': 18000,
                'yield_kg': 2500,
                'market_price_per_kg': 20
            },
            'wheat': {
                'cost_per_acre': 15000,
                'yield_kg': 2000,
                'market_price_per_kg': 25
            },
            'maize': {
                'cost_per_acre': 12000,
                'yield_kg': 3000,
                'market_price_per_kg': 18
            },
            'cotton': {
                'cost_per_acre': 25000,
                'yield_kg': 800,
                'market_price_per_kg': 60
            },
            'sugarcane': {
                'cost_per_acre': 20000,
                'yield_kg': 80000,
                'market_price_per_kg': 3
            },
            'potato': {
                'cost_per_acre': 10000,
                'yield_kg': 15000,
                'market_price_per_kg': 15
            },
            'tomato': {
                'cost_per_acre': 8000,
                'yield_kg': 20000,
                'market_price_per_kg': 25
            },
            'onion': {
                'cost_per_acre': 7000,
                'yield_kg': 12000,
                'market_price_per_kg': 20
            },
            'chickpea': {
                'cost_per_acre': 12000,
                'yield_kg': 1500,
                'market_price_per_kg': 80
            },
            'mustard': {
                'cost_per_acre': 10000,
                'yield_kg': 1200,
                'market_price_per_kg': 50
            }
        }
    
    def _initialize_rotation_data(self) -> Dict[str, List[str]]:
        """Initialize crop rotation recommendations"""
        return {
            'rice': ['wheat', 'mustard', 'chickpea'],
            'wheat': ['rice', 'maize', 'potato'],
            'maize': ['wheat', 'potato', 'tomato'],
            'cotton': ['wheat', 'chickpea', 'mustard'],
            'sugarcane': ['wheat', 'rice', 'maize'],
            'potato': ['wheat', 'maize', 'onion'],
            'tomato': ['wheat', 'maize', 'onion'],
            'onion': ['wheat', 'maize', 'potato'],
            'chickpea': ['wheat', 'rice', 'cotton'],
            'mustard': ['rice', 'wheat', 'cotton']
        }
    
    def estimate_profit(self, crop_names: List[str]) -> List[Dict]:
        """Estimate profit for given crops"""
        estimates = []
        
        for crop in crop_names:
            crop_lower = crop.lower()
            data = self.crop_cost_profit_data.get(crop_lower)
            
            if data:
                cost = data['cost_per_acre']
                yield_kg = data['yield_kg']
                price = data['market_price_per_kg']
                revenue = yield_kg * price
                profit = revenue - cost
                
                estimates.append({
                    'crop': crop.title(),
                    'cost_per_acre': f"₹{cost:,}",
                    'yield_kg': f"{yield_kg:,} kg",
                    'market_price_per_kg': f"₹{price}",
                    'revenue': f"₹{revenue:,}",
                    'net_profit': f"₹{profit:,}",
                    'profit_margin': f"{(profit/revenue)*100:.1f}%"
                })
            else:
                estimates.append({
                    'crop': crop.title(),
                    'cost_per_acre': 'N/A',
                    'yield_kg': 'N/A',
                    'market_price_per_kg': 'N/A',
                    'revenue': 'N/A',
                    'net_profit': 'N/A',
                    'profit_margin': 'N/A'
                })
        
        return estimates
    
    def suggest_crop_rotation(self, crop_names: List[str]) -> List[Dict]:
        """Suggest crop rotation for given crops"""
        rotation_data = []
        
        for crop in crop_names:
            crop_lower = crop.lower()
            next_crops = self.crop_rotation_map.get(crop_lower, ['No data available'])
            
            rotation_data.append({
                'current_crop': crop.title(),
                'recommended_next_crops': ', '.join(next_crops)
            })
        
        return rotation_data
    
    def get_crop_info(self, crop_name: str) -> Optional[Dict]:
        """Get detailed information about a specific crop"""
        crop_lower = crop_name.lower()
        return self.crop_cost_profit_data.get(crop_lower)
    
    def add_crop_data(self, crop_name: str, cost: float, yield_kg: float, price: float) -> bool:
        """Add or update crop data"""
        try:
            self.crop_cost_profit_data[crop_name.lower()] = {
                'cost_per_acre': cost,
                'yield_kg': yield_kg,
                'market_price_per_kg': price
            }
            logger.info(f"Added data for crop: {crop_name}")
            return True
        except Exception as e:
            logger.error(f"Error adding crop data: {e}")
            return False