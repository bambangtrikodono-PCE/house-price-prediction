"""
Script to retrain the model and output new coefficient values.
Run this script if you want to update the hardcoded values in src/house_price/core/config.py
"""
from src.house_price.core.model import HousePriceModel

def main():
    print("--- 🏗️  Training House Price Model (Ngamprah Area) ---")
    
    model = HousePriceModel()
    stats = model.train(n_samples=2000) # Use more samples for better stability
    
    print("\n✅ Model Trained Successfully!")
    print(f"   R2 Score: {stats['r2_score']:.4f}")
    print("\n--- 📋 NEW COEFFICIENTS ---")
    print("Copy and paste these values into 'src/house_price/core/config.py':\n")
    print(model.get_coefficients_string())
    print("\n---------------------------")

if __name__ == "__main__":
    main()
