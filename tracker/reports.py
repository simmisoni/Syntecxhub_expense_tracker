import pandas as pd
import matplotlib.pyplot as plt
from tracker.database import get_connection

def generate_monthly_summary(year_month):
    """
    Prints a summary of Income vs Expenses and a category breakdown  
    for a given month (Format: YYYY-MM).
    """
    with get_connection() as conn:
        df = pd.read_sql_query("SELECT * FROM entries", conn)
    
    if df.empty:
        print("\nNo data available to generate a summary.")
        return

    # Filter by Year-Month string safely
    df['month'] = df['date'].str.slice(0, 7)
    month_df = df[df['month'] == year_month]

    if month_df.empty:
        print(f"\nNo data found for {year_month}.")
        return

    print(f"\n=== SUMMARY FOR {year_month} ===")
    
    # Total Income vs Expenses
    totals = month_df.groupby('type')['amount'].sum()
    income = totals.get('Income', 0.0)
    expense = totals.get('Expense', 0.0)
    
    print(f"Total Income:  ${income:,.2f}")
    print(f"Total Expense: ${expense:,.2f}")
    print(f"Net Savings:   ${(income - expense):,.2f}")
    print("-" * 30)

    # Breakdown by Category
    print("Category Breakdown:")
    category_summary = month_df.groupby(['type', 'category'])['amount'].sum()
    for (etype, cat), amt in category_summary.items():
        print(f" - [{etype}] {cat}: ${amt:,.2f}")

def export_to_excel_csv(filename="financial_report"):
    """Exports all database records to an Excel file and a CSV file."""
    with get_connection() as conn:
        df = pd.read_sql_query("SELECT date, type, category, amount FROM entries", conn)
    
    if df.empty:
        print("No data to export.")
        return

    csv_file = f"{filename}.csv"
    excel_file = f"{filename}.xlsx"

    df.to_csv(csv_file, index=False)
    df.to_excel(excel_file, index=False)
    print(f"\nData successfully exported to:\n - {csv_file}\n - {excel_file}")

def export_charts(year_month):
    """Generates and saves a pie chart of expenses for the given month."""
    with get_connection() as conn:
        df = pd.read_sql_query("SELECT * FROM entries WHERE type='Expense'", conn)
    
    if df.empty:
        print("No expense data available to generate charts.")
        return

    df['month'] = df['date'].str.slice(0, 7)
    month_df = df[df['month'] == year_month]

    if month_df.empty:
        print(f"No expense data found for {year_month} to generate a chart.")
        return

    # Aggregate by category
    cat_totals = month_df.groupby('category')['amount'].sum()

    # Plotting
    plt.figure(figsize=(6, 6))
    cat_totals.plot(kind='pie', autopct='%1.1f%%', startangle=140, colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'])
    plt.title(f"Expense Breakdown - {year_month}")
    plt.ylabel('')  # Hides the default dataframe column label
    
    chart_filename = f"expense_chart_{year_month}.png"
    plt.tight_layout()
    plt.savefig(chart_filename)
    plt.close()
    print(f"Chart saved successfully as '{chart_filename}'")