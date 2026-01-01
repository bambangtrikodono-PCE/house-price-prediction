"""
Configuration constants for the House Price Prediction application.
These values represent the "Business Logic" and market assumptions for the West Bandung (Ngamprah) area.
"""

# Market Assumptions (in Million IDR)
BASE_LAND_PRICE = 2.5       # Base price per m2 for land close to toll
MIN_LAND_PRICE = 1.5        # Minimum price per m2 for land
LAND_PRICE_DECAY = 0.05     # Price drop per km from toll

CONSTRUCTION_COST = 4.0     # Cost per m2 for building
LEGAL_COST = 25.0           # Fixed cost for legalities
DEVELOPER_MARGIN = 0.25     # 25% Profit Margin for Developer

# Pre-trained Model Coefficients (Fallback/Embedded)
# These will be updated by the training script
MODEL_INTERCEPT = 78.59
MODEL_COEF_LAND = 2.79
MODEL_COEF_BUILDING = 4.94
MODEL_COEF_DIST = -8.17
