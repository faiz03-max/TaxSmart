import sqlite3
import pandas as pd
import os

# --- CONFIGURATION ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_FILE = os.path.join(BASE_DIR, 'database', 'tax_data.db')

def run_analysis():
    print("\n--- GENERATING TAX REPORT ---")
    
    if not os.path.exists(DB_FILE):
        print("Error: Database not found. Run etl_engine.py first!")
        return

    conn = sqlite3.connect(DB_FILE)

    # QUERY 1: Summary of Tax Deductions
    print("\n[1] ESTIMATED TAX SHIELDS BY CATEGORY")
    query_summary = """
    SELECT 
        Category, 
        COUNT(*) as Count,
        ROUND(SUM(Amount), 2) as Total_Spent, 
        ROUND(SUM(Tax_Savings), 2) as Tax_Saved
    FROM expenses
    WHERE Category != 'Personal (Non-Deductible)'
    GROUP BY Category
    ORDER BY Total_Spent DESC;
    """
    summary = pd.read_sql_query(query_summary, conn)
    print(summary)

    # QUERY 2: Audit Flag (Finding Personal Expenses)
    print("\n[2] AUDIT FLAG: PERSONAL EXPENSES FOUND")
    query_audit = """
    SELECT Date, Description, Amount 
    FROM expenses 
    WHERE Category = 'Personal (Non-Deductible)'
    """
    audit = pd.read_sql_query(query_audit, conn)
    print(audit)

    # Calculate Total Savings
    total_saved = summary['Tax_Saved'].sum()
    print(f"\n>>> TOTAL POTENTIAL TAX SAVINGS: ${total_saved:.2f}")

    conn.close()

if __name__ == "__main__":
    run_analysis()
    