"""
Highest Expense Module
Finds the largest single expense
"""

def highest_expense(expenses):
    """
    Find the highest expense entry
    
    Parameters:
    - expenses: list of expense dictionaries
    
    Returns:
    - dict: highest expense entry or None
    """
    if not expenses:
        print("No expenses recorded yet.")
        return None
    
    highest = max(expenses, key=lambda x: x['amount'])
    print(f"🔥 Highest Expense: ₹{highest['amount']:.2f}")
    print(f"   Category: {highest['category']}")
    print(f"   Date: {highest['date']}")
    if highest['description']:
        print(f"   Description: {highest['description']}")
    
    return highest