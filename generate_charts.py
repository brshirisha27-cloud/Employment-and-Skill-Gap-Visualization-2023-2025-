"""
generate_charts.py
Publication-Grade High-Resolution Visualization Suite (300 DPI)
Project: Employment and Skill-Gap Visualization (2023-2025)
Institution: BMSCE - CSE (DEV Academic Project)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set global publication styling
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['axes.edgecolor'] = '#333333'
plt.rcParams['axes.linewidth'] = 0.8

def setup_charts_dir(dir_path="charts"):
    os.makedirs(dir_path, exist_ok=True)
    return dir_path

def load_clean_data(csv_path="cleaned_employment_data.csv"):
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"{csv_path} not found. Please run clean_data.py first.")
    df = pd.read_csv(csv_path)
    return df

def generate_chart_1_skill_demand(df, output_dir):
    """
    1_skill_demand_bar.png: Horizontal bar chart of Top 15 most demanded skills with data labels.
    """
    print("Generating Chart 1: Top 15 Skill Demand Horizontal Bar Chart...")
    # Explode skills
    df_skills = df["Skills_Clean"].dropna().apply(lambda x: [s.strip() for s in str(x).split(",") if s.strip()])
    exploded = df_skills.explode()
    exploded = exploded[exploded.str.len() > 1]
    
    total_postings = len(df)
    skill_counts = exploded.value_counts().head(15)
    skill_pcts = (skill_counts / total_postings * 100)
    
    # Reverse order so highest is on top
    skill_counts = skill_counts.iloc[::-1]
    skill_pcts = skill_pcts.iloc[::-1]
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    colors = sns.color_palette("mako", n_colors=15)
    bars = ax.barh([s.title() for s in skill_counts.index], skill_counts.values, color=colors, height=0.68, edgecolor="#222222", linewidth=0.6)
    
    ax.set_title("Top 15 Most Demanded Technical Skills in Indian Tech Market (2023–2025)\nAcademic Dataset: 23,200 Professional Postings", 
                 fontsize=14, fontweight='bold', pad=15, color="#111111")
    ax.set_xlabel("Number of Job Postings Demanding Skill", fontsize=11, fontweight='semibold', labelpad=10)
    ax.set_ylabel("Technical Skill", fontsize=11, fontweight='semibold')
    ax.grid(axis='x', linestyle='--', alpha=0.5, color='#cccccc')
    ax.set_axisbelow(True)
    
    # Data labels with count and percentage
    max_val = skill_counts.max()
    for bar, pct in zip(bars, skill_pcts):
        w = bar.get_width()
        y = bar.get_y() + bar.get_height() / 2.0
        ax.text(w + (max_val * 0.012), y, f"{int(w):,}  ({pct:.1f}%)", 
                va='center', ha='left', fontsize=9.5, fontweight='bold', color="#222222")
        
    ax.set_xlim(0, max_val * 1.16)
    plt.tight_layout()
    
    out_file = os.path.join(output_dir, "1_skill_demand_bar.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved: {out_file}")

def generate_chart_2_salary_distribution(df, output_dir):
    """
    2_salary_distribution.png: Combined histogram/KDE of overall salaries and boxplot across top roles.
    """
    print("Generating Chart 2: Salary Distribution & Role Boxplot...")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # Left: Histogram & KDE
    mean_sal = df["Salary_Numeric"].mean()
    median_sal = df["Salary_Numeric"].median()
    
    sns.histplot(df["Salary_Numeric"], kde=True, ax=ax1, color="#2b5c8f", bins=30, edgecolor="#1a365d", alpha=0.65)
    ax1.axvline(mean_sal, color='#d9381e', linestyle='--', linewidth=2, label=f'Mean Salary: ₹{mean_sal:.1f} LPA')
    ax1.axvline(median_sal, color='#2e7d32', linestyle='-', linewidth=2.2, label=f'Median Salary: ₹{median_sal:.1f} LPA')
    
    ax1.set_title("Overall Tech Salary Distribution (LPA)\nKernel Density Estimate & Histogram", fontsize=12.5, fontweight='bold', pad=12)
    ax1.set_xlabel("Salary in Lakhs Per Annum (LPA)", fontsize=10.5, fontweight='semibold')
    ax1.set_ylabel("Job Postings Count", fontsize=10.5, fontweight='semibold')
    ax1.legend(frameon=True, facecolor='white', framealpha=0.9, fontsize=10)
    ax1.grid(axis='y', linestyle='--', alpha=0.5)
    
    # Right: Boxplot by Job Role sorted by median
    role_order = df.groupby("Job_Role")["Salary_Numeric"].median().sort_values(ascending=False).index.tolist()
    palette = sns.color_palette("Blues_r", n_colors=len(role_order))
    
    sns.boxplot(data=df, x="Salary_Numeric", y="Job_Role", order=role_order, hue="Job_Role", palette=palette, legend=False, ax=ax2, 
                fliersize=2, width=0.55, linewidth=1.2)
    
    ax2.set_title("Salary Ranges Across Core Tech Roles\nRanked by Median Annual Compensation", fontsize=12.5, fontweight='bold', pad=12)
    ax2.set_xlabel("Salary in Lakhs Per Annum (LPA)", fontsize=10.5, fontweight='semibold')
    ax2.set_ylabel("Core Job Role", fontsize=10.5, fontweight='semibold')
    ax2.grid(axis='x', linestyle='--', alpha=0.5)
    
    # Annotate median values on the boxplot
    role_medians = df.groupby("Job_Role")["Salary_Numeric"].median()
    for idx, role in enumerate(role_order):
        med = role_medians[role]
        ax2.text(med + 1.2, idx, f"₹{med:.1f} LPA", va='center', ha='left', fontsize=9, fontweight='bold', color="#111111")
        
    ax2.set_xlim(0, 95)
    
    fig.suptitle("Indian Tech Employment Market: Comprehensive Salary Analysis (2023–2025)", fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    
    out_file = os.path.join(output_dir, "2_salary_distribution.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved: {out_file}")

def generate_chart_3_three_year_trend(df, output_dir):
    """
    3_three_year_trend.png: Multi-line trend graph tracking top skill demand across 2023, 2024, 2025.
    """
    print("Generating Chart 3: Three-Year Technical Skill Evolution Trend...")
    
    # Explode skills with year
    df_skills = df[["Year", "Skills_Clean"]].copy()
    df_skills["Skill_Clean"] = df_skills["Skills_Clean"].dropna().apply(lambda x: [s.strip() for s in str(x).split(",") if s.strip()])
    exploded = df_skills.explode("Skill_Clean")
    exploded = exploded[exploded["Skill_Clean"].str.len() > 1]
    
    tracked_skills = ["python", "sql", "machine learning", "genai", "llms", "docker", "aws", "data analysis"]
    yearly_totals = df["Year"].value_counts().sort_index()
    
    trend_data = {}
    for skill in tracked_skills:
        skill_yr = exploded[exploded["Skill_Clean"] == skill].groupby("Year").size()
        pct_series = (skill_yr / yearly_totals * 100).reindex([2023, 2024, 2025], fill_value=0)
        trend_data[skill] = pct_series
        
    trend_df = pd.DataFrame(trend_data)
    
    fig, ax = plt.subplots(figsize=(13, 8))
    
    markers = ['o', 's', '^', 'D', 'v', 'P', 'X', 'p']
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b', '#e377c2', '#7f7f7f']
    
    years = [2023, 2024, 2025]
    for idx, skill in enumerate(tracked_skills):
        vals = trend_df[skill].values
        line = ax.plot(years, vals, marker=markers[idx], linewidth=2.4, markersize=8, 
                       color=colors[idx], label=skill.title())
        # Annotate end point (2025)
        ax.text(2025.04, vals[-1], f"{skill.title()} ({vals[-1]:.1f}%)", 
                va='center', ha='left', fontsize=9.5, fontweight='bold', color=colors[idx])
        
    ax.set_title("Three-Year Skill Demand Trajectory in India Tech Postings (2023 vs. 2024 vs. 2025)\nTracking Market Transformation: The Rise of Generative AI, Cloud & LLMs", 
                 fontsize=13.5, fontweight='bold', pad=15)
    ax.set_xlabel("Job Posting Year", fontsize=11, fontweight='semibold', labelpad=10)
    ax.set_ylabel("Percentage of Total Job Postings Demanding Skill (%)", fontsize=11, fontweight='semibold', labelpad=10)
    ax.set_xticks(years)
    ax.set_xticklabels(["2023\n(Post-Pandemic Stabilization)", "2024\n(GenAI Adoption Wave)", "2025\n(Enterprise AI & Cloud Maturity)"], fontsize=10)
    ax.set_xlim(2022.9, 2025.45)
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.legend(title="Key Technical Skills", bbox_to_anchor=(0.02, 0.98), loc='upper left', frameon=True, facecolor='white', framealpha=0.95, fontsize=9.5)
    
    plt.tight_layout()
    out_file = os.path.join(output_dir, "3_three_year_trend.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved: {out_file}")

def generate_chart_4_job_role_comparison(df, output_dir):
    """
    4_job_role_comparison.png: Grouped/stacked bar chart comparing job roles across Experience Tiers and Work Modes.
    """
    print("Generating Chart 4: Job Role Comparison (Experience Tiers & Work Modes)...")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7.5))
    
    # Order of roles
    role_order = ["Data Scientist", "Business Analyst", "ML Engineer", "Data Analyst", "Data Engineer", "Software Engineer"]
    
    # Subplot 1: Experience Tier Distribution across Job Roles
    exp_order = ["Fresher (0-1 Yrs)", "Junior (1-3 Yrs)", "Mid-Level (3-6 Yrs)", "Senior (6+ Yrs)"]
    exp_ct = pd.crosstab(df["Job_Role"], df["Experience_Tier"]).reindex(index=role_order, columns=exp_order)
    exp_pct = exp_ct.div(exp_ct.sum(axis=1), axis=0) * 100
    
    exp_colors = ["#a1d99b", "#41ab5d", "#238b45", "#005a32"]
    exp_pct.plot(kind="barh", stacked=True, ax=ax1, color=exp_colors, edgecolor="#222222", width=0.65)
    
    ax1.set_title("Experience Tier Composition by Job Role\n(Fresher vs. Junior vs. Mid vs. Senior)", fontsize=12, fontweight='bold', pad=12)
    ax1.set_xlabel("Percentage Composition (%)", fontsize=10.5, fontweight='semibold')
    ax1.set_ylabel("Core Job Role", fontsize=10.5, fontweight='semibold')
    ax1.set_xlim(0, 100)
    ax1.legend(title="Experience Tier", loc='lower right', frameon=True, facecolor='white', framealpha=0.9, fontsize=9)
    ax1.grid(axis='x', linestyle='--', alpha=0.5)
    
    # Subplot 2: Work Mode Distribution across Job Roles
    wm_order = ["On-Site", "Hybrid", "Remote"]
    wm_ct = pd.crosstab(df["Job_Role"], df["Work_Mode"]).reindex(index=role_order, columns=wm_order)
    wm_pct = wm_ct.div(wm_ct.sum(axis=1), axis=0) * 100
    
    wm_colors = ["#3182bd", "#9ecae1", "#de2d26"]
    wm_pct.plot(kind="barh", stacked=True, ax=ax2, color=wm_colors, edgecolor="#222222", width=0.65)
    
    ax2.set_title("Workplace Flexibility: Work Mode by Job Role\n(On-Site vs. Hybrid vs. Fully Remote)", fontsize=12, fontweight='bold', pad=12)
    ax2.set_xlabel("Percentage Composition (%)", fontsize=10.5, fontweight='semibold')
    ax2.set_ylabel("")
    ax2.set_xlim(0, 100)
    ax2.legend(title="Work Mode", loc='lower right', frameon=True, facecolor='white', framealpha=0.9, fontsize=9.5)
    ax2.grid(axis='x', linestyle='--', alpha=0.5)
    
    fig.suptitle("Job Role Structural Comparisons: Seniority Demands & Workplace Flexibility", fontsize=14, fontweight='bold', y=1.01)
    plt.tight_layout()
    
    out_file = os.path.join(output_dir, "4_job_role_comparison.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved: {out_file}")

def generate_chart_5_skill_role_heatmap(df, output_dir):
    """
    5_skill_role_heatmap.png: Annotated Seaborn heatmap mapping Top 12 Skills against Top 6 Job Roles.
    """
    print("Generating Chart 5: Skill x Job Role Co-occurrence Heatmap...")
    
    # Explode skills with Job_Role
    df_skills = df[["Job_Role", "Skills_Clean"]].copy()
    df_skills["Skill_Clean"] = df_skills["Skills_Clean"].dropna().apply(lambda x: [s.strip() for s in str(x).split(",") if s.strip()])
    exploded = df_skills.explode("Skill_Clean")
    exploded = exploded[exploded["Skill_Clean"].str.len() > 1]
    
    top12_skills = ["python", "sql", "machine learning", "genai", "llms", "data analysis", "docker", "aws", "power bi", "tableau", "excel", "git"]
    top6_roles = ["Data Scientist", "ML Engineer", "Data Engineer", "Data Analyst", "Business Analyst", "Software Engineer"]
    
    # Compute percentage of postings in each role that require each skill
    matrix_data = pd.DataFrame(index=top12_skills, columns=top6_roles)
    
    for role in top6_roles:
        role_total = (df["Job_Role"] == role).sum()
        role_skill_counts = exploded[exploded["Job_Role"] == role]["Skill_Clean"].value_counts()
        for skill in top12_skills:
            cnt = role_skill_counts.get(skill, 0)
            matrix_data.loc[skill, role] = round((cnt / role_total) * 100, 1)
            
    matrix_data = matrix_data.astype(float)
    matrix_data.index = [s.title() for s in matrix_data.index]
    
    fig, ax = plt.subplots(figsize=(11, 9))
    
    sns.heatmap(matrix_data, annot=True, fmt=".1f", cmap="YlGnBu", cbar_kws={'label': 'Skill Requirement Frequency (% of Role Postings)'},
                linewidths=1.0, linecolor='white', ax=ax, annot_kws={"fontsize": 10, "weight": "bold"})
    
    ax.set_title("Skill × Job Role Penetration Heatmap (%)\nCo-occurrence and Specialization Mapping for Tech Positions", 
                 fontsize=13.5, fontweight='bold', pad=15)
    ax.set_xlabel("Core Job Role", fontsize=11.5, fontweight='semibold', labelpad=10)
    ax.set_ylabel("Technical Skill", fontsize=11.5, fontweight='semibold')
    plt.xticks(rotation=20, ha='right', fontsize=10.5, fontweight='semibold')
    plt.yticks(rotation=0, fontsize=10.5, fontweight='semibold')
    
    plt.tight_layout()
    out_file = os.path.join(output_dir, "5_skill_role_heatmap.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved: {out_file}")

def generate_chart_6_skill_gap_analysis(df, output_dir):
    """
    6_skill_gap_analysis.png: Comparative grouped bar / dumbbell chart illustrating gap between industry demand and fresher requirements.
    """
    print("Generating Chart 6: Industry vs. Fresher Skill-Gap Analysis Chart...")
    
    # Explode skills
    df_skills = df[["Experience_Tier", "Skills_Clean"]].copy()
    df_skills["Skill_Clean"] = df_skills["Skills_Clean"].dropna().apply(lambda x: [s.strip() for s in str(x).split(",") if s.strip()])
    exploded = df_skills.explode("Skill_Clean")
    exploded = exploded[exploded["Skill_Clean"].str.len() > 1]
    
    total_industry = len(df)
    total_fresher = len(df[df["Experience_Tier"] == "Fresher (0-1 Yrs)"])
    
    industry_counts = exploded["Skill_Clean"].value_counts()
    fresher_counts = exploded[exploded["Experience_Tier"] == "Fresher (0-1 Yrs)"]["Skill_Clean"].value_counts()
    
    top15_skills = industry_counts.head(15).index.tolist()
    
    gap_data = pd.DataFrame(index=top15_skills)
    gap_data["Industry_%"] = (industry_counts[top15_skills] / total_industry * 100).round(2)
    gap_data["Fresher_%"] = (fresher_counts.reindex(top15_skills).fillna(0) / total_fresher * 100).round(2)
    gap_data["Gap_%"] = (gap_data["Industry_%"] - gap_data["Fresher_%"]).round(2)
    
    # Sort by Industry %
    gap_data = gap_data.sort_values(by="Industry_%", ascending=True)
    
    fig, ax = plt.subplots(figsize=(13, 8.5))
    
    y_pos = np.arange(len(gap_data))
    bar_height = 0.36
    
    b1 = ax.barh(y_pos + bar_height/2, gap_data["Industry_%"], height=bar_height, color="#2b5c8f", label="Overall Industry Demand (%)", edgecolor="#1a365d")
    b2 = ax.barh(y_pos - bar_height/2, gap_data["Fresher_%"], height=bar_height, color="#f39c12", label="Fresher Entry Requirement (%)", edgecolor="#b9770e")
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels([s.title() for s in gap_data.index], fontsize=10.5, fontweight='semibold')
    ax.set_xlabel("Requirement Prevalence in Job Descriptions (%)", fontsize=11, fontweight='semibold', labelpad=10)
    ax.set_title("Industry Demand vs. Fresher Entry Skill-Gap Analysis\nIdentifying Critical Employability Hurdles & Graduate Gateways", 
                 fontsize=13.5, fontweight='bold', pad=15)
    ax.grid(axis='x', linestyle='--', alpha=0.5)
    ax.legend(loc='lower right', frameon=True, facecolor='white', framealpha=0.95, fontsize=10.5)
    
    # Annotate gaps
    for idx, (ind_val, frsh_val, gap) in enumerate(zip(gap_data["Industry_%"], gap_data["Fresher_%"], gap_data["Gap_%"])):
        max_x = max(ind_val, frsh_val)
        delta_color = "#c0392b" if gap > 2.0 else ("#27ae60" if gap < 0 else "#2c3e50")
        sign = "+" if gap > 0 else ""
        ax.text(max_x + 1.0, idx, f"Gap: {sign}{gap:.1f}%", va='center', ha='left', fontsize=9, fontweight='bold', color=delta_color)
        
    ax.set_xlim(0, max(gap_data["Industry_%"].max(), gap_data["Fresher_%"].max()) * 1.18)
    plt.tight_layout()
    
    out_file = os.path.join(output_dir, "6_skill_gap_analysis.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved: {out_file}")

def main():
    print("=" * 60)
    print("STEP 4: Generating Publication-Grade Visualizations (300 DPI)")
    print("=" * 60)
    output_dir = setup_charts_dir("charts")
    df = load_clean_data()
    
    generate_chart_1_skill_demand(df, output_dir)
    generate_chart_2_salary_distribution(df, output_dir)
    generate_chart_3_three_year_trend(df, output_dir)
    generate_chart_4_job_role_comparison(df, output_dir)
    generate_chart_5_skill_role_heatmap(df, output_dir)
    generate_chart_6_skill_gap_analysis(df, output_dir)
    
    print("\n[OK] All 6 high-resolution charts successfully generated in ./charts/")

if __name__ == "__main__":
    main()
