# Employment and Skill-Gap Visualization (2023–2025)

**A 2023–2025 Study of the Indian Tech Job Market — Data Exploration & Visualization (DEV · `23CS5PCDEV`)**  
*B.M.S. College of Engineering (BMSCE), Bengaluru — Department of Computer Science & Engineering*

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.67-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-7.1-3F4F75?logo=plotly&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.9-F7931E?logo=scikit-learn&logoColor=white)

---

## Overview

This project analyzes **23,200 standardized Indian tech job postings** across **2023, 2024, and 2025** spanning **6 core roles** and **15 tech hubs**. It combines exploratory data analysis (EDA), statistical hypothesis testing, machine learning salary prediction, unsupervised market segmentation, and an interactive **Streamlit** web application (**SkillMap Studio**) to quantify how industry expectations have shifted—and where fresh engineering graduates face the steepest skill gaps.

---

## Key Findings

- **Foundational Dominance:** **Python** (`32.45%`) and **SQL** (`31.79%`) remain the #1 and #2 most demanded skills across all three years.
- **GenAI & Containerization Surge:** **GenAI** rose from `2.86%` (2023) to `35.49%` (2025), and **Docker** jumped from `5.98%` to `38.27%` in 2025.
- **Compensation Benchmarks:** Overall median salary is **₹24.10 LPA** (mean **₹25.63 LPA**, IQR **₹19.25–₹35.10 LPA**). **ML Engineers** (`₹37.15 LPA`) and **Data Scientists** (`₹34.50 LPA`) command the highest medians, while **Senior (6+ Yrs)** professionals earn **4.04×–5.11×** Fresher pay.
- **Regional Hubs:** **Bengaluru** accounts for `40.60%` of postings (`9,419` jobs, median `₹28.35 LPA`), with **Hyderabad** leading median pay (`₹30.40 LPA`).
- **Fresher Skill-Gap:** Only `6.61%` of postings target Freshers (`0–1 Yrs`). The largest positive gaps between overall industry demand and fresher requirements appear in **Python** (`+4.92 pp`), **SQL** (`+4.07 pp`), and **AWS** (`+3.58 pp`).

---

## 10 Analytical Objectives

| # | Objective | Focus |
|---|---|---|
| 1 | Core Skill Demand | Rank the Top 15 technical skills across 23,200 postings |
| 2 | 3-Year Skill Evolution | Track 2023–2025 shifts in Python, SQL, GenAI, LLMs, Docker & Cloud |
| 3 | Salary Distribution | Measure central tendency, spread, and IQR in LPA |
| 4 | Role Compensation | Compare pay distributions across 6 core tech roles |
| 5 | Regional Hubs | Benchmark volume and median pay across Indian tech cities |
| 6 | Career Multipliers | Quantify Senior (`6+ Yrs`) vs. Fresher (`0–1 Yrs`) pay ratios |
| 7 | Seniority Composition | Measure Fresher, Junior, Mid-Level, and Senior hiring shares |
| 8 | Workplace Flexibility | Compare On-Site, Hybrid, and Remote availability by role |
| 9 | Skill × Role Clusters | Map technology stacks across roles via co-occurrence heatmaps |
| 10 | Fresher Skill-Gap | Identify entry-level deficits to guide curriculum & career prep |

---

## Interactive Web Application (`app.py`)

The Streamlit application uses a **Clean Light Mode** interface with a **Warm Editorial Sunset** Plotly palette and a two-stage flow:

1. **Start View — Project Details:** Presents the project goal, dataset pipeline summary, 10 analytical objectives, and highlights before entering the dashboard.
2. **Main Dashboard (9 Tabs):**
   - **Skill Demand:** Top 15 skills bar chart & 3-year trajectory line chart.
   - **Salary Landscape:** Salary histogram + marginal box plot, role-wise box plots, and top-8 city benchmarks.
   - **Roles & Modes:** 100% stacked composition charts for Experience Tiers and Work Modes.
   - **Skill Heatmap:** Annotated `12 × 6` Skill × Job Role penetration matrix.
   - **Fresher Skill-Gap:** Grouped bar comparison & gap classification table.
   - **Data Explorer:** Live search across 23,200 records with CSV export.
   - **10 Objectives:** Live filter-reactive resolution table mapping each objective to its chart.
   - **ML & Stats:** Interactive `HistGradientBoostingRegressor` salary predictor (`R² = 0.607`, `MAE = ±₹4.55 LPA`), 2025 Role Readiness recommender, and **SciPy Kruskal-Wallis H-Tests**.
   - **Resume AI:** `.txt` résumé skill extractor (testable with [`sample_resume.txt`](sample_resume.txt)), 6-role fit scorer, What-If upskilling simulator, `.md` career roadmap export, and **K-Means (k = 4)** market segmentation.

Every chart includes a structured **Graph Details · What it shows · Key insight** card.

---

## Repository Structure

```text
├── app.py                                  # Two-stage Streamlit dashboard & ML/AI app
├── .streamlit/config.toml                  # Clean Light Mode theme configuration
├── clean_data.py                           # 5-stage cleaning, IQR audit & skill normalization
├── build_master_dataset.py                 # Merges 2023–2025 raw datasets into master CSV/XLSX
├── run_queries.py                          # Analytical queries & analysis_summary.md generator
├── generate_charts.py                      # Generates 300/400-DPI static figures in charts/
├── generate_report_docx.py                 # Generates VTU-compliant Word report (.docx)
├── create_professional_presentation.py     # Generates 16-slide PowerPoint deck (.pptx)
├── generate_script_doc_and_pdf.py          # Generates 4-member speaking script (.docx & .pdf)
├── cleaned_employment_data.csv             # Final cleaned dataset (23,200 rows × 12 cols)
├── sample_resume.txt                       # Sample résumé for testing the Resume AI tab
├── charts/                                 # Publication-grade PNG figures & code screenshots
├── AAT_Project_Report.docx / .pdf          # Final academic project report
├── AAT_Project_Presentation.pptx / .pdf    # Final 16-slide presentation
├── PRESENTATION_SCRIPT.docx / .pdf         # Team speaking script & Viva Q&A guide
└── requirements.txt                        # Python dependencies
```

> **Note:** The raw 2023 source file `job_skills-2023.csv` (672 MB) is excluded via `.gitignore` due to GitHub's 100 MB file limit; the cleaned and combined datasets (`cleaned_employment_data.csv`, `Combined_Employment_2023_2025.*`) are included.

---

## Quick Start

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Run the Dashboard Locally
```powershell
streamlit run app.py
```
Open **http://localhost:8501** in your browser.

### 3. Re-run the Full Pipeline (Optional)
```powershell
python clean_data.py
python run_queries.py
python generate_charts.py
python generate_report_docx.py
python create_professional_presentation.py
python generate_script_doc_and_pdf.py
```

---

## System Architecture

```mermaid
flowchart LR
    A["Raw Datasets (2023–2025)\nKaggle / Job Portals"] --> B["build_master_dataset.py\nSchema Merge (23,201 rows)"]
    B --> C["clean_data.py\nDeduplication, IQR Audit,\nMedian Imputation & Skill Norm."]
    C --> D[("cleaned_employment_data.csv\n23,200 rows × 12 cols")]

    D --> E["run_queries.py\nanalysis_summary.md"]
    D --> F["generate_charts.py\n400-DPI Static Figures (charts/)"]
    D --> G["app.py (SkillMap Studio)\nProject Details → 9-Tab Dashboard"]

    G --> G1["EDA Visualizations\nTabs 1–5 + Per-Graph Insights"]
    G --> G2["Data Explorer & 10 Objectives\nTabs 6–7"]
    G --> G3["ML, Stats & Career AI\nHistGradientBoosting · Kruskal-Wallis\nResume AI · K-Means (k=4)"]

    F --> H["Automated Deliverables\nReport (.docx/.pdf) · PPTX (.pptx/.pdf)\nSpeaking Script (.docx/.pdf)"]
```

---

## UN SDG Alignment
- **SDG 8 (Decent Work & Economic Growth):** Salary transparency and youth employability metrics.
- **SDG 4 (Quality Education):** Data-driven curriculum alignment for GenAI, SQL, and cloud deployment.
- **SDG 9 (Industry, Innovation & Infrastructure):** Open-source analytics supporting India's AI talent pipeline.
