"""PocketLedger command-line application."""
from datetime import datetime
from src.database import initialize_database, get_totals
from src.transactions import validate_amount, record_income, record_expense, list_transactions
from src.reports import build_report
from src.ai_summary import create_financial_summary


def money(value):
    return f"₹{value:,.2f}"


def ask_transaction(transaction_type):
    label = "Income" if transaction_type == "income" else "Expense"
    try:
        amount = validate_amount(input("Enter amount (₹): ").strip())
        description = input("Enter description: ").strip()
        if not description:
            print("Description cannot be empty.")
            return
        if transaction_type == "income":
            record_income(amount, description)
        else:
            record_expense(amount, description)
        print(f"\n{label} added successfully!")
    except ValueError as error:
        print(f"Invalid input: {error}")


def show_transactions():
    items = list_transactions()
    if not items:
        print("\nNo transactions found.")
        return
    print("\n{:<5} {:<10} {:>12}  {:<25} {}".format(
        "ID", "TYPE", "AMOUNT", "DESCRIPTION", "DATE"))
    print("-" * 85)
    for item in items:
        print("{:<5} {:<10} {:>12}  {:<25} {}".format(
            item["id"], item["transaction_type"].upper(),
            money(item["amount"]), item["description"][:25],
            item["created_at"]
        ))


def show_balance():
    totals = get_totals()
    print("\n========== CURRENT BALANCE ==========")
    print(f"Total income : {money(totals['income'])}")
    print(f"Total expense: {money(totals['expense'])}")
    print("-------------------------------------")
    print(f"Balance      : {money(totals['balance'])}")


def show_report(period):
    report = build_report(period)
    totals = report["totals"]
    print(f"\n========== {period.upper()} REPORT ==========")
    print(f"Income : {money(totals['income'])}")
    print(f"Expense: {money(totals['expense'])}")
    print(f"Balance: {money(totals['balance'])}")
    print(f"Transactions: {len(report['transactions'])}")


def show_reports_menu():
    """Let the user choose a daily, weekly or monthly report."""
    print("\nReport period:")
    print("1. Daily")
    print("2. Weekly")
    print("3. Monthly")
    choice = input("Choose report period: ").strip()
    periods = {"1": "daily", "2": "weekly", "3": "monthly"}
    if choice in periods:
        show_report(periods[choice])
    else:
        print("Invalid report choice.")


def show_ai_summary():
    print("\nGenerating AI financial summary...")
    print(create_financial_summary())


def print_menu():
    print("\n========================================")
    print("              POCKETLEDGER")
    print("========================================")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View All Transactions")
    print("4. Check Balance")
    print("5. Daily Report")
    print("6. AI Financial Summary")
    print("7. Exit")
    print("========================================")


def main():
    initialize_database()
    print("Welcome to PocketLedger!")
    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            ask_transaction("income")
        elif choice == "2":
            ask_transaction("expense")
        elif choice == "3":
            show_transactions()
        elif choice == "4":
            show_balance()
        elif choice == "5":
            show_reports_menu()
        elif choice == "6":
            show_ai_summary()
        elif choice == "7":
            print("Thank you for using PocketLedger. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
     try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
