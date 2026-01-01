"""
Financial calculation module for house mortgages (KPR).
"""

def calculate_mortgage(price_principal, dp_percent, rate_percent, tenor_years):
    """
    Calculates monthly mortgage payment.
    
    Args:
        price_principal (float): Total price of the property.
        dp_percent (float): Down Payment in percent (e.g. 20.0 for 20%).
        rate_percent (float): Annual Interest Rate in percent (e.g. 8.5).
        tenor_years (int): Length of loan in years.
        
    Returns:
        dict: {
            'loan_amount': float,
            'monthly_payment': float,
            'dp_amount': float
        }
    """
    dp_amount = price_principal * (dp_percent / 100)
    loan_amount = price_principal - dp_amount
    
    if tenor_years <= 0:
        return {
            'loan_amount': loan_amount,
            'monthly_payment': 0,
            'dp_amount': dp_amount
        }
    
    # Monthly interest rate
    rate_monthly = (rate_percent / 100) / 12
    num_payments = tenor_years * 12
    
    if rate_monthly == 0:
         monthly_payment = loan_amount / num_payments
    else:
        # Standard Annuity Formula: M = P [ i(1 + i)^n ] / [ (1 + i)^n – 1]
        monthly_payment = loan_amount * (rate_monthly * (1 + rate_monthly)**num_payments) / ((1 + rate_monthly)**num_payments - 1)
        
    return {
        'loan_amount': loan_amount,
        'monthly_payment': monthly_payment,
        'dp_amount': dp_amount
    }
