"""
Module for generating synthetic but realistic housing market data for West Bandung.
"""
import numpy as np
import pandas as pd
from .config import (
    BASE_LAND_PRICE, MIN_LAND_PRICE, LAND_PRICE_DECAY,
    CONSTRUCTION_COST, LEGAL_COST, DEVELOPER_MARGIN
)

def calculate_realistic_price(row):
    """
    Calculates a realistic developer selling price based on cost-plus strategy.
    
    Args:
        row (pd.Series): A row containing 'land_area', 'building_area', 'dist_toll'
        
    Returns:
        float: Estimated selling price in Million IDR
    """
    # 1. Land Cost Calculation
    land_price_per_m = BASE_LAND_PRICE - (row['dist_toll'] * LAND_PRICE_DECAY)
    land_price_per_m = max(land_price_per_m, MIN_LAND_PRICE)
    
    total_land_cost = row['land_area'] * land_price_per_m
    
    # 2. Construction Cost
    total_construction_cost = row['building_area'] * CONSTRUCTION_COST
    
    # 3. Total HPP (Harga Pokok Produksi)
    hpp = total_land_cost + total_construction_cost + LEGAL_COST
    
    # 4. Sell Price with Margin
    sell_price = hpp * (1 + DEVELOPER_MARGIN)
    
    # Add random market noise (+/- 5%) to simulate negotiation/variation
    noise = np.random.uniform(-0.05, 0.05)
    sell_price = sell_price * (1 + noise)
    
    return sell_price

def generate_market_data(n_samples=1000, seed=42):
    """
    Generates a DataFrame of synthetic housing data.
    
    Args:
        n_samples (int): Number of samples to generate.
        seed (int): Random seed for reproducibility.
        
    Returns:
        pd.DataFrame: DataFrame with columns [land_area, building_area, dist_toll, price]
    """
    np.random.seed(seed)
    
    data = {
        'land_area': np.random.randint(60, 200, n_samples),
        'dist_toll': np.random.uniform(1.0, 10.0, n_samples).round(1)
    }
    
    # Building area depends on land area (logic: 40-80% of land area)
    building_areas = []
    for land in data['land_area']:
        # Ensure minimum building size (e.g., Type 36)
        min_build = 36
        max_build = int(land * 0.8)
        if max_build < min_build:
            max_build = min_build
        
        building_areas.append(np.random.randint(min_build, max_build + 1))
        
    data['building_area'] = building_areas
    
    df = pd.DataFrame(data)
    df['price'] = df.apply(calculate_realistic_price, axis=1)
    
    return df
