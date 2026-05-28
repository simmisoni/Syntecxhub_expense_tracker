from datetime import datetime
from tracker.database import initialize_db, add_entry
from tracker.utils import validate_date, get_valid_float
from tracker.reports import generate_monthly_summary, export_to_excel_csv, export_charts

def main_menu():
    initialize_db()
    
    while True:
        print("\n=============================")
        print("    EXPENSE TRACKER CLI      ")
        print("=============================")
        print("1. Add Income/Expense")
        print("2. View Monthly Summary")
        print("3. Export Data (Excel/CSV)")
        print("4. Export Monthly Expense Chart")
        print("5. Exit")
        print("=============================")
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == "1":
            # Entry Type
            print("\nType: [1] Expense  [2] Income")
            type_choice = input("Select type: ").strip()
            entry_type = "Income" if type_choice == "2" else "Expense"
            
            # Date Input
            date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
            if not date_input:
                date_str = datetime.today().strftime('%Y-%m-%d')
            else:
                while not validate_date(date_input):
                    print("Invalid date format. Please try again.")
                    date_input = input("Enter date (YYYY-MM-DD): ").strip()
                date_str = date_input
            
            # Category & Amount
            category = input(f"Enter category (e.g., Food, Salary, Rent): ").strip().capitalize()
            amount = get_valid_float("Enter amount: $")
            
            # Save
            add_entry(date_str, entry_type, category, amount)
            print(f"\nSuccessfully added: {entry_type} | {category} | ${amount:.2f} on {date_str}")
            
        elif choice == "2":
            ym = input("Enter Month to summarize (YYYY-MM) [e.g., 2026-05]: ").strip()
            if len(ym) == 7 and ym[4] == '-':
                generate_monthly_summary(ym)
            else:
                print("Invalid format. Use YYYY-MM.")
                
        elif choice == "3":
            filename = input("Enter file name prefix (default: financial_report): ").strip()
            if filename:
                export_to_excel_csv(filename)
            else:
                export_to_excel_csv()
                
        elif choice == "4":
            ym = input("Enter Month for chart (YYYY-MM) [e.g., 2026-05]: ").strip()
            if len(ym) == 7 and ym[4] == '-':
                export_charts(ym)
            else:
                print("Invalid format. Use YYYY-MM.")
                
        elif choice == "5":
            print("\nThank you for using Expense Tracker CLI! Goodbye.")
            break
        else:
            print("Invalid choice. Please pick an option between 1 and 5.")

if __name__ == "__main__":
    main_menu()