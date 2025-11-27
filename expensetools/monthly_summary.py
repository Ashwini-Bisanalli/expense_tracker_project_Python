"""
Monthly Summary Module
Groups expenses by month
"""
from datetime import datetime

def monthly_summary(expenses):
    """
    Group expenses by month and show totals
    
    Parameters:
    - expenses: list of expense dictionaries
    
    Returns:
    - dict: month-wise totals
    """
    if not expenses:
        print("No expenses recorded yet.")
        return {}
    
    summary = {}
    for exp in expenses:
        date_obj = datetime.strptime(exp['date'], '%Y-%m-%d')
        month_key = date_obj.strftime('%Y-%m')  # Format: 2024-11
        summary[month_key] = summary.get(month_key, 0) + exp['amount']
    
    print("\n📅 Monthly Summary:")
    print("-" * 40)
    for month, total in sorted(summary.items()):
        month_name = datetime.strptime(month, '%Y-%m').strftime('%B %Y')
        print(f"{month_name:20s}: ₹{total:>10.2f}")
    print("-" * 40)
    
    return summary