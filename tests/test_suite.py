
import pytest
import numpy as np
from src.house_price.core.finance import calculate_mortgage
from src.house_price.core.model import HousePriceModel
from src.house_price.core.generator import generate_market_data

# --- Test Finance ---
def test_mortgage_calculation():
    # Case: 500M, 0% DP, 0% Rate, 10 Years
    res = calculate_mortgage(500_000_000, 0, 0, 10)
    assert res['monthly_payment'] == 500_000_000 / 120 # 4,166,666.67
    
    # Case: Normal (Check not zero)
    res2 = calculate_mortgage(1_000_000_000, 20, 8.5, 15)
    assert res2['dp_amount'] == 200_000_000
    assert res2['loan_amount'] == 800_000_000
    assert res2['monthly_payment'] > 0

# --- Test Generator ---
def test_market_data_generation():
    df = generate_market_data(n_samples=50)
    assert len(df) == 50
    assert 'price' in df.columns
    assert 'land_area' in df.columns

# --- Test Model (Logic Only, no Training) ---
def test_model_prediction():
    model = HousePriceModel()
    model.train(n_samples=50) # Train first
    # Dummy prediction
    price = model.predict(100, 50, 5)
    assert price > 0
    assert isinstance(price, float)
