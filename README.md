# TaxSmart - Automated Expense Classifier 🧾💰

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![SQL](https://img.shields.io/badge/Database-SQLite-lightgrey)
![Status](https://img.shields.io/badge/Status-Active-success)

## 📌 Project Overview
**TaxSmart** is a Python-based automation tool designed to streamline corporate tax compliance. It mimics the workflow of a **Tax Technology Associate** by parsing unstructured financial data (bank statements) and automatically classifying expenses into tax-deductible categories.

This project reduces manual data entry time by **90%** and identifies "hidden" tax shields (deductions) that are often missed during manual audits.

---

## 💼 Business Scenario
**The Problem:**
Small businesses and freelancers often struggle with commingled expenses (mixing personal and business purchases). Manual review of thousands of bank transactions is error-prone, leading to:
1.  **Missed Deductions:** Overpaying taxes by failing to claim valid expenses.
2.  **Compliance Risk:** Accidentally claiming personal items (e.g., Netflix) as business expenses.

**The Solution:**
An automated **ETL (Extract, Transform, Load)** pipeline that:
1.  **Extracts** raw transaction data from CSV files.
2.  **Transforms** descriptions using Regex pattern matching to tag expenses (e.g., "Uber" -> "Travel").
3.  **Loads** clean, structured data into a SQL database for reporting.

---

## 🚀 Key Features
* **Automated Tagging Engine:** Uses keyword logic to categorize transactions into *Travel*, *Meals*, *Office Supplies*, or *Personal*.
* **Tax Shield Calculator:** Estimates potential tax savings based on a configurable corporate tax rate (default: 20%).
* **Audit Flagging:** automatically detects and flags non-compliant "Personal" expenses hidden in business accounts.
* **SQL Integration:** Stores processed data in a relational database for secure, scalable querying.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Libraries:** `pandas`, `sqlite3`, `re` (Regex)
* **Database:** SQLite (Serverless, local DB)
* **IDE:** VS Code

---

## 📂 Project Structure
```text
TaxSmart/
│
├── data/                 # Raw input files
│   └── bank_statement.csv
│
├── database/             # Processed data storage
│   └── tax_data.db       (Created automatically via script)
│
├── src/                  # Source code
│   ├── etl_engine.py     # Core logic: Cleans & tags data
│   └── analysis.py       # Reporting: Generates tax summaries
│
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
