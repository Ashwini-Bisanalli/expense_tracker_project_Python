"""
Category Summary Module
Groups expenses by category
"""

def category_summary(expenses):
    """
    Group expenses by category and show totals
    
    Parameters:
    - expenses: list of expense dictionaries
    
    Returns:
    - dict: category-wise totals
    """
    if not expenses:
        print("No expenses recorded yet.")
        return {}
    
    summary = {}
    for exp in expenses:
        cat = exp['category']
        summary[cat] = summary.get(cat, 0) + exp['amount']
    
    print("\n📊 Category-wise Summary:")
    print("-" * 40)
    for cat, total in sorted(summary.items(), key=lambda x: x[1], reverse=True):
        print(f"{cat:20s}: ₹{total:>10.2f}")
    print("-" * 40)
    
    return summary