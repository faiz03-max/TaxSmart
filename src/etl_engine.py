import pandas as pd
import sqlite3
import re
import os

# --- CONFIGURATION ---
# We use 'os' to make sure paths work regardless of where you run the script from
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_FILE = os.path.join(BASE_DIR, 'data', 'bank_statement.csv')
DB_FILE = os.path.join(BASE_DIR, 'database', 'tax_data.db')

def run_etl():
    print("--- STARTING ETL PROCESS ---")
    
    # 1. LOAD DATA
    if not os.path.exists(INPUT_FILE):
        print(f"Error: File not found at {INPUT_FILE}")
        return
        
    print(f"Loading data from: {INPUT_FILE}")
    df = pd.read_csv(INPUT_FILE)

    # 2. TRANSFORM DATA (The "Brain")
    def classify_expense(desc):
        desc = desc.lower()
        if re.search(r'uber|lyft|taxi|delta|airline|shell|fuel', desc):
            return 'Travel & Transport'
        elif re.search(r'dinner|lunch|starbucks|mcdonalds|food', desc):
            return 'Meals & Entertainment'
        elif re.search(r'office|staples|amzn|wework|adobe|software', desc):
            return 'Office & Operations'
        elif re.search(r'netflix|spotify|gym', desc):
            return 'Personal (Non-Deductible)'
        else:
            return 'Uncategorized'

    print("Classifying expenses...")
    df['Category'] = df['Description'].apply(classify_expense)

    # Calculate Tax Shield (Assume 20% corporate tax rate)
    # Personal items get 0 savings.
    df['Tax_Savings'] = df.apply(
        lambda x: x['Amount'] * 0.20 if x['Category'] != 'Personal (Non-Deductible)' else 0, 
        axis=1
    )

    # 3. LOAD TO DATABASE
    print(f"Saving to database: {DB_FILE}")
    conn = sqlite3.connect(DB_FILE)
    
    # Write to SQL (replace table if it exists)
    df.to_sql('expenses', conn, if_exists='replace', index=False)
    
    conn.close()
    print("--- ETL SUCCESSFUL ---")

if __name__ == "__main__":
    run_etl()