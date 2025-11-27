"""
Add Expense Module
Handles adding new expenses to the tracker
"""
from datetime import datetime

def add_expense(expenses, amount, category, description=""):
    """
    Add a new expense to the list
    
    Parameters:
    - expenses: list of expense dictionaries
    - amount: float, expense amount
    - category: str, expense category
    - description: str, optional description
    
    Returns:
    - Updated expenses list
    """
    expense = {
        'date': datetime.now().strftime('%Y-%m-%d'),
        'amount': float(amount),
        'category': category.strip().title(),
        'description': description.strip()
    }
    
    expenses.append(expense)
    print(f"✅ Expense added: ₹{amount} for {category}")
    return expenses