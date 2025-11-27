"""
Expense Tracker - Main Program
Uses the expensetools package
"""

# Import functions from our package
from expensetools.add_expense import add_expense
from expensetools.total_expense import total_expense
from expensetools.highest_expense import highest_expense
from expensetools.category_summary import category_summary
from expensetools.monthly_summary import monthly_summary
from expensetools.budget_predictor import predict_budget_status

def display_menu():
    """Display the main menu"""
    print("\n" + "="*50)
    print("💰 EXPENSE TRACKER SYSTEM")
    print("="*50)
    print("1. Add New Expense")
    print("2. View Total Expenses")
    print("3. View Highest Expense")
    print("4. Category-wise Summary")
    print("5. Monthly Summary")
    print("6. 🔥 Budget Prediction (Unique Feature)")
    print("7. View All Expenses")
    print("8. Exit")
    print("="*50)

def view_all_expenses(expenses):
    """Display all expenses in a formatted table"""
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    print("\n📋 ALL EXPENSES:")
    print("-" * 70)
    print(f"{'Date':<12} {'Category':<15} {'Amount':>10} {'Description':<30}")
    print("-" * 70)
    
    for exp in expenses:
        desc = exp['description'][:27] + '...' if len(exp['description']) > 30 else exp['description']
        print(f"{exp['date']:<12} {exp['category']:<15} ₹{exp['amount']:>9.2f} {desc:<30}")
    
    print("-" * 70)

def main():
    """Main program logic"""
    expenses = []
    monthly_budget = None
    
    print("\n🎉 Welcome to Expense Tracker!")
    
    # Set monthly budget at start
    while True:
        try:
            budget_input = input("\n💵 Set your monthly budget (₹): ").strip()
            if budget_input:
                monthly_budget = float(budget_input)
                print(f"✅ Monthly budget set to ₹{monthly_budget:.2f}")
                break
        except ValueError:
            print("❌ Please enter a valid number!")
    
    while True:
        display_menu()
        choice = input("\n👉 Enter your choice (1-8): ").strip()
        
        if choice == '1':
            # Add expense
            try:
                amount = float(input("Enter amount (₹): "))
                category = input("Enter category (Food/Transport/Shopping/Bills/Other): ")
                description = input("Enter description (optional): ")
                add_expense(expenses, amount, category, description)
            except ValueError:
                print("❌ Invalid amount! Please enter a number.")
        
        elif choice == '2':
            # Total expenses
            total_expense(expenses)
        
        elif choice == '3':
            # Highest expense
            highest_expense(expenses)
        
        elif choice == '4':
            # Category summary
            category_summary(expenses)
        
        elif choice == '5':
            # Monthly summary
            monthly_summary(expenses)
        
        elif choice == '6':
            # Budget prediction (UNIQUE FEATURE)
            if monthly_budget:
                predict_budget_status(expenses, monthly_budget)
            else:
                print("❌ Monthly budget not set!")
        
        elif choice == '7':
            # View all expenses
            view_all_expenses(expenses)
        
        elif choice == '8':
            # Exit
            print("\n👋 Thank you for using Expense Tracker!")
            print("💾 Expenses saved in memory. Goodbye!")
            break
        
        else:
            print("❌ Invalid choice! Please enter 1-8.")
        
        input("\nPress Enter to continue...")

if __name__ == "_main_":
    main()