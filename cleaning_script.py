import pandas as pd

# --- 1. Load Data ---
# The original file was identified as tab-delimited.
try:
    df = pd.read_csv('marketing_campaign.csv', sep='\t')
except FileNotFoundError:
    print("Error: 'marketing_campaign.csv' not found. Please ensure the file is in the directory.")
    exit()

# --- 2. Rename and Standardize Columns ---
print("Step 2: Standardizing column names...")
df.columns = df.columns.str.lower().str.replace(' ', '_')

# --- 3. Handle Missing Values (Income) ---
print("Step 3: Handling missing 'income' values...")
# Found 24 missing values. Imputing with the median to maintain distribution shape.
median_income = df['income'].median()
df['income'].fillna(median_income, inplace=True)

# --- 4. Handle Duplicates ---
print("Step 4: Checking and removing duplicates...")
rows_before_drop = len(df)
df.drop_duplicates(inplace=True)
rows_after_drop = len(df)
print(f"   -> {rows_before_drop - rows_after_drop} duplicates removed.")

# --- 5. Date Conversion ---
print("Step 5: Converting 'dt_customer' to datetime...")
# Format based on inspection ('DD-MM-YYYY')
df['dt_customer'] = pd.to_datetime(df['dt_customer'], format='%d-%m-%Y')

# --- 6. Standardize Categorical Values ---
print("Step 6: Standardizing categorical features...")

# Standardize Education
df['education'] = df['education'].replace('2n Cycle', '2nd Cycle')
print("   -> '2n Cycle' in education standardized to '2nd Cycle'.")

# Standardize Marital Status: Group unusual/low-frequency categories
statuses_to_replace = ['Alone', 'Absurd', 'YOLO']
df['marital_status'] = df['marital_status'].replace(statuses_to_replace, 'Other')
print(f"   -> Marital statuses {statuses_to_replace} grouped into 'Other'.")

# --- 7. Final Cleanup: Drop Constant/Non-Informative Columns ---
print("Step 7: Dropping constant columns...")
# Columns Z_CostContact and Z_Revenue were found to have only one unique value (3 and 11, respectively).
df.drop(columns=['z_costcontact', 'z_revenue'], inplace=True, errors='ignore')
print("   -> 'z_costcontact' and 'z_revenue' dropped.")

# --- 8. Save Cleaned Dataset ---
cleaned_file_path = 'marketing_campaign_cleaned.csv'
df.to_csv(cleaned_file_path, index=False)
print("\n--- Cleaning Complete ---")
print(f"Cleaned dataset saved to {cleaned_file_path}")
print(f"Final shape: {df.shape[0]} rows, {df.shape[1]} columns.")


