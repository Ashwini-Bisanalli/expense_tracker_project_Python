"""
Total Expense Module
Calculates the sum of all expenses
"""

def total_expense(expenses):
    """
    Calculate total of all expenses
    
    Parameters:
    - expenses: list of expense dictionaries
    
    Returns:
    - float: total amount
    """
    if not expenses:
        print("No expenses recorded yet.")
        return 0.0
    
    total = sum(exp['amount'] for exp in expenses)
    print(f"💰 Total Expenses: ₹{total:.2f}")
    return total