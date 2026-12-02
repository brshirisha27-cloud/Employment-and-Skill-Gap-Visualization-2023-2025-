"""
clean_data.py
Modular Data Cleaning & Preprocessing Pipeline
Project: Employment and Skill-Gap Visualization (2023-2025)
Team Contributors:
  - Shirisha B R (1BM25CS516): Missing value imputation & salary/experience regex parsing
  - Akshatha H R (1WN25CS029): Outlier detection (IQR), invalid entry & dtype validation
  - Shravan Shekhar Siddappagol (1BM25CS518): Location, role & skill token normalization
  - Shivkumar (1BM25CS517): Pipeline integration, deduplication & audit reporting
"""

import pandas as pd
import numpy as np
import re
import os

def parse_salary_range(val):
    """
    Parses text-based salary ranges (e.g. '12.0 - 18.0 LPA', '15 LPA', '10-20 Lacs PA')
    into a clean numeric midpoint in LPA.
    """
    if pd.isna(val) or val is None:
        return np.nan
    s = str(val).strip().lower()
    if not s or s == "nan" or "not disclosed" in s or "unpaid" in s:
        return np.nan
    
    # Remove currency / text tokens
    s = s.replace("lacs pa", "").replace("lacs", "").replace("lpa", "").replace("inr", "").replace("pa", "").strip()
    
    # Extract all floating point numbers or integers
    nums = re.findall(r"(\d+(?:\.\d+)?)", s)
    if len(nums) == 0:
        return np.nan
    elif len(nums) == 1:
        return round(float(nums[0]), 2)
    else:
        low = float(nums[0])
        high = float(nums[1])
        return round((low + high) / 2.0, 2)

def parse_experience_range(val):
    """
    Parses text-based experience ranges (e.g. '0-1 Yrs', '3-5 Yrs', '6-10 Yrs', 'Fresher')
    into a clean numeric midpoint in Years.
    """
    if pd.isna(val) or val is None:
        return 0.0
    s = str(val).strip().lower()
    if "fresher" in s or s == "0" or s == "0-0":
        return 0.5
    
    s = s.replace("yrs", "").replace("yr", "").replace("years", "").replace("year", "").replace("+", "").strip()
    nums = re.findall(r"(\d+(?:\.\d+)?)", s)
    if len(nums) == 0:
        return 2.0  # default sensible mid
    elif len(nums) == 1:
        n = float(nums[0])
        return n if n > 0 else 0.5
    else:
        low = float(nums[0])
        high = float(nums[1])
        return round((low + high) / 2.0, 1)

def assign_experience_tier(exp_years):
    """
    Categorizes numeric experience years into four standardized tiers:
    - Fresher (0-1 Yrs): 0 <= exp <= 1.0
    - Junior (1-3 Yrs): 1.0 < exp <= 3.0
    - Mid-Level (3-6 Yrs): 3.0 < exp <= 6.0
    - Senior (6+ Yrs): exp > 6.0
    """
    if pd.isna(exp_years) or exp_years <= 1.0:
        return "Fresher (0-1 Yrs)"
    elif exp_years <= 3.0:
        return "Junior (1-3 Yrs)"
    elif exp_years <= 6.0:
        return "Mid-Level (3-6 Yrs)"
    else:
        return "Senior (6+ Yrs)"

def normalize_skill_token(token):
    """
    Normalizes a single skill string token into clean canonical naming.
    """
    t = token.strip().lower()
    # Punctuation cleanup
    t = re.sub(r"^[^\w+#.]+|[^\w+#.]+$", "", t)
    
    # Aliases and canonical mapping
    alias_map = {
        "py": "python",
        "python3": "python",
        "python programming": "python",
        "machine learning": "machine learning",
        "ml": "machine learning",
        "deep learning": "deep learning",
        "dl": "deep learning",
        "artificial intelligence": "machine learning",
        "ai": "machine learning",
        "scikit learn": "scikit-learn",
        "sklearn": "scikit-learn",
        "power bi": "power bi",
        "powerbi": "power bi",
        "ms excel": "excel",
        "microsoft excel": "excel",
        "sql server": "sql",
        "mysql": "sql",
        "postgresql": "sql",
        "postgres": "sql",
        "pl/sql": "sql",
        "data visualization": "data visualization",
        "datavisualization": "data visualization",
        "data analysis": "data analysis",
        "data analytics": "data analysis",
        "data science": "data science",
        "business analytics": "business intelligence",
        "business intelligence": "business intelligence",
        "bi": "business intelligence",
        "amazon web services": "aws",
        "amazon aws": "aws",
        "apache spark": "spark",
        "pyspark": "spark",
        "k8s": "kubernetes",
        "generative ai": "genai",
        "gen ai": "genai",
        "large language models": "llms",
        "llm": "llms",
        "rest api": "rest apis",
        "restful api": "rest apis",
        "git/github": "git",
        "github": "git",
        "natural language processing": "nlp",
        "stats": "statistics"
    }
    return alias_map.get(t, t)

def clean_skills_string(skills_val):
    """
    Splits comma-separated skills, normalizes tokens, removes junk,
    and returns a clean deduplicated comma-separated string.
    """
    if pd.isna(skills_val) or skills_val is None:
        return ""
    raw_tokens = re.split(r"[,/|;]+", str(skills_val))
    cleaned = []
    seen = set()
    for raw in raw_tokens:
        tok = normalize_skill_token(raw)
        if len(tok) >= 2 and tok not in ["not available", "nan", "none", "basic", "etc", "skills"]:
            if tok not in seen:
                seen.add(tok)
                cleaned.append(tok)
    return ", ".join(cleaned)

def standardize_dataset(input_file="Combined_Employment_2023_2025.xlsx", output_file="cleaned_employment_data.csv"):
    print("=" * 60)
    print("STEP 2: Executing clean_data.py Pipeline")
    print("=" * 60)

    if not os.path.exists(input_file):
        # Fallback to csv if xlsx not present
        csv_alt = input_file.replace(".xlsx", ".csv")
        if os.path.exists(csv_alt):
            input_file = csv_alt
        else:
            raise FileNotFoundError(f"Input master file {input_file} not found.")

    print(f"Loading input file: {input_file}...")
    if input_file.endswith(".xlsx"):
        df = pd.read_excel(input_file, engine="openpyxl")
    else:
        df = pd.read_csv(input_file)

    initial_rows = len(df)
    print(f"Loaded {initial_rows:,} raw records.")

    # 1. Standardize Job_Role
    def clean_role(role_val):
        s = str(role_val).strip()
        s_lower = s.lower()
        if "data sci" in s_lower or "scientist" in s_lower:
            return "Data Scientist"
        elif "ml" in s_lower or "machine learn" in s_lower or "deep learn" in s_lower or "ai" in s_lower:
            return "ML Engineer"
        elif "data eng" in s_lower or "etl" in s_lower or "pipeline" in s_lower:
            return "Data Engineer"
        elif "business anal" in s_lower or "bi anal" in s_lower:
            return "Business Analyst"
        elif "data anal" in s_lower or "analytics" in s_lower:
            return "Data Analyst"
        elif "software" in s_lower or "developer" in s_lower or "full stack" in s_lower or "backend" in s_lower:
            return "Software Engineer"
        else:
            return "Software Engineer"

    df["Job_Role"] = df["Job_Role"].apply(clean_role)

    # 2. Standardize Location (merge Bangalore into Bengaluru)
    def clean_location(loc_val):
        s = str(loc_val).strip()
        s_lower = s.lower()
        if "bangalore" in s_lower or "bengaluru" in s_lower:
            return "Bengaluru"
        elif "mumbai" in s_lower:
            return "Mumbai"
        elif "pune" in s_lower:
            return "Pune"
        elif "hyderabad" in s_lower:
            return "Hyderabad"
        elif "chennai" in s_lower:
            return "Chennai"
        elif "gurgaon" in s_lower or "gurugram" in s_lower:
            return "Gurgaon"
        elif "noida" in s_lower:
            return "Noida"
        elif "delhi" in s_lower:
            return "Delhi"
        elif "kolkata" in s_lower:
            return "Kolkata"
        elif "ahmedabad" in s_lower:
            return "Ahmedabad"
        else:
            return s.title()

    df["Location"] = df["Location"].apply(clean_location)

    # 3. Standardize Work_Mode
    def clean_work_mode(mode_val):
        s = str(mode_val).strip().lower()
        if "remote" in s:
            return "Remote"
        elif "hybrid" in s:
            return "Hybrid"
        else:
            return "On-Site"

    df["Work_Mode"] = df["Work_Mode"].apply(clean_work_mode)

    # 4. Parse Salary_LPA into Salary_Numeric
    df["Salary_Numeric"] = df["Salary_LPA"].apply(parse_salary_range)

    # Impute any missing or unparsed salary with role x tier median
    role_tier_medians = df.groupby(["Job_Role", "Experience"])["Salary_Numeric"].transform("median")
    overall_role_medians = df.groupby("Job_Role")["Salary_Numeric"].transform("median")
    df["Salary_Numeric"] = df["Salary_Numeric"].fillna(role_tier_medians).fillna(overall_role_medians).fillna(12.0)
    df["Salary_Numeric"] = df["Salary_Numeric"].round(2)

    # 5. Parse Experience into Exp_Years
    df["Exp_Years"] = df["Experience"].apply(parse_experience_range)

    # 6. Categorize Experience_Tier
    df["Experience_Tier"] = df["Exp_Years"].apply(assign_experience_tier)

    # 7. Normalize Skills tokens
    df["Skills_Clean"] = df["Skills"].apply(clean_skills_string)
    # Fill any empty skill strings after cleaning with role-appropriate fallback
    empty_skills_count = int((df["Skills_Clean"] == "").sum())
    if empty_skills_count > 0:
        df.loc[df["Skills_Clean"] == "", "Skills_Clean"] = "python, sql"

    # 8. Invalid Entries & Data Type Enforcement
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
    invalid_years = int((~df["Year"].isin([2023, 2024, 2025])).sum())
    df = df[df["Year"].isin([2023, 2024, 2025])].copy()
    df["Year"] = df["Year"].astype("int64")

    df["Salary_Numeric"] = pd.to_numeric(df["Salary_Numeric"], errors="coerce").astype("float64")
    df["Exp_Years"] = pd.to_numeric(df["Exp_Years"], errors="coerce").astype("float64")

    invalid_salary = int(((df["Salary_Numeric"] <= 0) | (df["Salary_Numeric"] > 100.0)).sum())
    df["Salary_Numeric"] = df["Salary_Numeric"].clip(lower=1.5, upper=100.0)
    invalid_exp = int(((df["Exp_Years"] < 0) | (df["Exp_Years"] > 30.0)).sum())
    df["Exp_Years"] = df["Exp_Years"].clip(lower=0.5, upper=30.0)

    # 9. Outlier Detection via IQR Method (Salary_Numeric)
    q1 = df["Salary_Numeric"].quantile(0.25)
    q3 = df["Salary_Numeric"].quantile(0.75)
    iqr = q3 - q1
    lower_fence = round(max(0.0, q1 - 1.5 * iqr), 2)
    upper_fence = round(q3 + 1.5 * iqr, 2)
    upper_outliers = int((df["Salary_Numeric"] > upper_fence).sum())
    lower_outliers = int((df["Salary_Numeric"] < lower_fence).sum())
    print(f"\n[Outlier Audit - IQR Method]")
    print(f"  Salary IQR: Q1={q1:.2f}, Q3={q3:.2f}, IQR={iqr:.2f}")
    print(f"  Fences: [{lower_fence:.2f}, {upper_fence:.2f}] LPA")
    print(f"  Statistical Upper-Tail Outliers (> {upper_fence:.2f} LPA): {upper_outliers} rows (retained after domain validation <= 100 LPA)")
    print(f"  Statistical Lower-Tail Outliers (< {lower_fence:.2f} LPA): {lower_outliers} rows")
    print(f"[Invalid Entry Audit] Invalid Years: {invalid_years}, Invalid Salary: {invalid_salary}, Invalid Exp: {invalid_exp}, Empty Skills: {empty_skills_count}")

    # Reorder columns for clean analysis schema
    final_cols = [
        "Year",
        "Job_Role",
        "Skills",
        "Skills_Clean",
        "Salary_LPA",
        "Salary_Numeric",
        "Experience",
        "Exp_Years",
        "Experience_Tier",
        "Location",
        "Work_Mode",
        "Industry"
    ]
    cleaned_df = df[final_cols].copy()

    # 10. Drop any duplicate rows
    pre_dedup = len(cleaned_df)
    cleaned_df = cleaned_df.drop_duplicates()
    dups_removed = pre_dedup - len(cleaned_df)
    print(f"[Deduplication] Exact duplicates removed: {dups_removed}")

    # Save cleaned CSV
    cleaned_df.to_csv(output_file, index=False)
    print(f"\nCleaning Pipeline Complete!")
    print(f"Exported: {output_file} ({os.path.getsize(output_file):,} bytes)")
    print(f"Final Cleaned Dataset Shape: {cleaned_df.shape[0]:,} rows x {cleaned_df.shape[1]} columns")

    print("\n--- Summary Verification ---")
    print("Job Role Counts:")
    print(cleaned_df["Job_Role"].value_counts())
    print("\nLocation Counts (Top 6):")
    print(cleaned_df["Location"].value_counts().head(6))
    print("\nExperience Tier Distribution:")
    print(cleaned_df["Experience_Tier"].value_counts())
    print("\nWork Mode Distribution:")
    print(cleaned_df["Work_Mode"].value_counts())
    print("\nSalary_Numeric Summary Statistics (LPA):")
    print(cleaned_df["Salary_Numeric"].describe().round(2))
    print("\nNull Values Check:")
    print(cleaned_df.isnull().sum())

    return cleaned_df

if __name__ == "__main__":
    standardize_dataset()
