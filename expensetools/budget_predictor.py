"""
Budget Predictor Module
🔥 UNIQUE FEATURE: Predicts if you'll exceed monthly budget
"""
from datetime import datetime

def predict_budget_status(expenses, monthly_budget):
    """
    🔥 UNIQUE FEATURE: Predictive Budget Warning System
    
    Analyzes your current spending rate and predicts if you'll exceed
    your monthly budget based on daily average spending.
    
    Parameters:
    - expenses: list of expense dictionaries
    - monthly_budget: float, your monthly budget limit
    
    Returns:
    - dict: prediction results
    """
    if not expenses:
        print("No expenses to analyze yet.")
        return None
    
    # Get current month's expenses
    current_month = datetime.now().strftime('%Y-%m')
    current_expenses = [
        exp for exp in expenses 
        if exp['date'].startswith(current_month)
    ]
    
    if not current_expenses:
        print(f"No expenses recorded for {datetime.now().strftime('%B %Y')} yet.")
        return None
    
    # Calculate current spending
    current_total = sum(exp['amount'] for exp in current_expenses)
    
    # Calculate days passed and remaining
    today = datetime.now().day
    days_in_month = 30  # Simplified
    days_remaining = days_in_month - today
    
    # Calculate daily average and predict month-end total
    daily_avg = current_total / today
    predicted_total = current_total + (daily_avg * days_remaining)
    
    # Budget status
    remaining_budget = monthly_budget - current_total
    predicted_excess = predicted_total - monthly_budget
    
    print("\n🎯 BUDGET PREDICTION ANALYSIS")
    print("=" * 50)
    print(f"Monthly Budget: ₹{monthly_budget:.2f}")
    print(f"Spent so far:   ₹{current_total:.2f} ({(current_total/monthly_budget*100):.1f}%)")
    print(f"Remaining:      ₹{remaining_budget:.2f}")
    print(f"\nDaily Average:  ₹{daily_avg:.2f}")
    print(f"Days Remaining: {days_remaining}")
    print(f"Predicted Total: ₹{predicted_total:.2f}")
    
    if predicted_total > monthly_budget:
        print(f"\n⚠  WARNING: You're likely to EXCEED budget by ₹{predicted_excess:.2f}!")
        print(f"💡 Suggestion: Reduce daily spending to ₹{remaining_budget/days_remaining:.2f}")
    else:
        safe_amount = monthly_budget - predicted_total
        print(f"\n✅ SAFE: You're on track! ₹{safe_amount:.2f} buffer remaining.")
        print(f"💡 You can spend up to ₹{remaining_budget/days_remaining:.2f} daily.")
    
    print("=" * 50)
    
    return {
        'current_total': current_total,
        'predicted_total': predicted_total,
        'budget_status': 'EXCEED' if predicted_total > monthly_budget else 'SAFE',
        'daily_avg': daily_avg,
        'days_remaining': days_remaining
    }