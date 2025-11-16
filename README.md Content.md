# 📊 Task 1: Data Cleaning and Preprocessing - Marketing Campaign Data

This repository contains the results and code for the first task: cleaning and preparing a raw dataset for a marketing campaign analysis.

## 📝 Objective

To clean and prepare the `marketing_campaign.csv` dataset, which contained missing values, inconsistent formats, and non-informative columns, for subsequent analysis.

## ✨ Changes & Cleaning Steps

| Action                       | Column(s) Affected           | Detail                                                                                                |
| :--------------------------- | :--------------------------- | :---------------------------------------------------------------------------------------------------- |
| **Missing Value Imputation** | `income`                     | 24 missing values were imputed using the **median** income to maintain the overall distribution.      |
| **Duplicates**               | All rows                     | **No duplicate rows** were found in the dataset.                                                      |
| **Column Renaming**          | All columns                  | Converted column headers to **snake_case** for consistency (e.g., `Year_Birth` -> `year_birth`).      |
| **Data Type Conversion**     | `dt_customer`                | Converted from object/string format (`dd-mm-yyyy`) to the **datetime** type.                          |
| **Text Standardization**     | `education`                  | Corrected '2n Cycle' to **'2nd Cycle'**.                                                              |
| **Text Standardization**     | `marital_status`             | Grouped unusual/low-count statuses ('Alone', 'Absurd', 'YOLO') into **'Other'**.                      |
| **Feature Removal**          | `z_costcontact`, `z_revenue` | Dropped these two columns as they were **constant** across all records, offering no analytical value. |

## 🛠️ Files in Repository

- `marketing_campaign.csv`: The original, raw dataset.
- `marketing_campaign_cleaned.csv`: The final, cleaned dataset ready for analysis.
- `cleaning_script.py`: The Python script used to perform all data cleaning and preprocessing steps.
