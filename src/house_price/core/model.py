"""
Module for training and using the Linear Regression model.
"""
from sklearn.linear_model import LinearRegression
import pandas as pd
import numpy as np
from .generator import generate_market_data

class HousePriceModel:
    def __init__(self):
        self.model = LinearRegression()
        self.is_trained = False
        
    def train(self, n_samples=1000):
        """Generates data and trains the model."""
        df = generate_market_data(n_samples)
        X = df[['land_area', 'building_area', 'dist_toll']]
        y = df['price']
        
        self.model.fit(X, y)
        self.is_trained = True
        
        return {
            'intercept': self.model.intercept_,
            'coef': self.model.coef_,
            'r2_score': self.model.score(X, y)
        }
        
    def predict(self, land_area, building_area, dist_toll):
        """
        Predicts price for a single instance.
        """
        if not self.is_trained:
            raise ValueError("Model has not been trained yet.")
            
        X_new = pd.DataFrame([[land_area, building_area, dist_toll]], 
                             columns=['land_area', 'building_area', 'dist_toll'])
        return self.model.predict(X_new)[0]
    
    def get_coefficients_string(self):
        """Returns a formatted string of coefficients for use in app config."""
        if not self.is_trained:
            return "Model not trained."
            
        return (
            f"INTERCEPT = {self.model.intercept_:.2f}\n"
            f"COEF_LAND = {self.model.coef_[0]:.2f}\n"
            f"COEF_BUILDING = {self.model.coef_[1]:.2f}\n"
            f"COEF_DIST = {self.model.coef_[2]:.2f}"
        )
