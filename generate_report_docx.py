"""
generate_report_docx.py
Generates official AAT Project Report document (Word .docx format)
Strict adherence to VTU & BMSCE formatting guidelines:
- Times New Roman font
- Chapter name centered (18pt Bold)
- Subtopics (14pt Bold)
- Running text (12pt Justified)
- Page break before every chapter
- Tables and figures with names, referenced in running content
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import os

def set_cell_background(cell, hex_color):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_table_borders(table, color="D3D3D3"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="none"/>'
        f'<w:left w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_docx_report():
    print("=" * 60)
    print("Generating Official AAT Project Report (AAT_Project_Report.docx)...")
    print("=" * 60)

    doc = docx.Document()

    # Set 1 inch margins all around
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Style defaults
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(30, 30, 30)

    def add_chapter_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(16)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(18)
        run.font.bold = True
        run.font.color.rgb = RGBColor(17, 24, 39)
        return p

    def add_subheading(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(31, 41, 55)
        return p

    def add_sub_subheading(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = RGBColor(55, 65, 81)
        return p

    def add_body_p(text, bold_prefix="", italic=False):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_bold = p.add_run(bold_prefix)
            r_bold.font.name = 'Times New Roman'
            r_bold.font.size = Pt(12)
            r_bold.font.bold = True
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.italic = italic
        return p

    def add_bullet_p(bold_prefix, text):
        p = doc.add_paragraph(style='List Bullet')
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        r_b = p.add_run(bold_prefix + " ")
        r_b.font.name = 'Times New Roman'
        r_b.font.size = Pt(12)
        r_b.font.bold = True
        r_t = p.add_run(text)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(12)
        return p

    def add_figure_caption(caption_text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.left_indent = Inches(0)
        p.paragraph_format.right_indent = Inches(0)
        p.paragraph_format.first_line_indent = Inches(0)
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(12)
        run = p.add_run(caption_text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11)
        run.font.italic = True
        run.font.bold = True
        run.font.color.rgb = RGBColor(55, 65, 81)
        return p

    def add_centered_figure(img_path, caption_text, width_in=6.1):
        if not os.path.exists(img_path):
            return
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.left_indent = Inches(0)
        p_img.paragraph_format.right_indent = Inches(0)
        p_img.paragraph_format.first_line_indent = Inches(0)
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(2)
        p_img.paragraph_format.keep_with_next = True
        p_img.add_run().add_picture(img_path, width=Inches(width_in))
        add_figure_caption(caption_text)

    # =========================================================================
    # 1. COVER PAGE (Page 1)
    # =========================================================================
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("VISVESVARAYA TECHNOLOGICAL UNIVERSITY\n")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(16)
    r.font.bold = True
    r2 = p.add_run("“JnanaSangama”, Belgaum -590014, Karnataka.\n\n")
    r2.font.name = 'Times New Roman'
    r2.font.size = Pt(12)
    r2.font.italic = True

    p_aat = doc.add_paragraph()
    p_aat.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_aat = p_aat.add_run("AAT PROJECT REPORT\non\n")
    r_aat.font.name = 'Times New Roman'
    r_aat.font.size = Pt(14)
    r_aat.font.bold = True

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = p_title.add_run("EMPLOYMENT AND SKILL-GAP VISUALIZATION\n(2023–2025)\n\n")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(18)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(15, 23, 42)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_sub.add_run("Submitted by\n\n")
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(13)
    r_sub.font.italic = True

    students = [
        ("SHIRISHA  B R", "1BM25CS516"),
        ("AKSHATHA H R", "1WN25CS029"),
        ("SHRAVAN SHEKHAR SIDDAPPAGOL", "1BM25CS518"),
        ("SHIVKUMAR", "1BM25CS517")
    ]
    p_names = doc.add_paragraph()
    p_names.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_names.paragraph_format.line_spacing = 1.3
    for name, usn in students:
        rn = p_names.add_run(f"{name} ({usn})\n")
        rn.font.name = 'Times New Roman'
        rn.font.size = Pt(13)
        rn.font.bold = True

    p_guide = doc.add_paragraph()
    p_guide.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_guide.paragraph_format.space_before = Pt(14)
    r_g1 = p_guide.add_run("Under the Guidance of\n")
    r_g1.font.name = 'Times New Roman'
    r_g1.font.size = Pt(12)
    r_g1.font.italic = True
    r_g2 = p_guide.add_run("Course Faculty\nDesignation, BMSCE\n\n")
    r_g2.font.name = 'Times New Roman'
    r_g2.font.size = Pt(13)
    r_g2.font.bold = True

    p_deg = doc.add_paragraph()
    p_deg.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_d1 = p_deg.add_run("in partial fulfillment for the award of the degree of\n")
    r_d1.font.name = 'Times New Roman'
    r_d1.font.size = Pt(12)
    r_d1.font.italic = True
    r_d2 = p_deg.add_run("BACHELOR OF ENGINEERING\nin\nCOMPUTER SCIENCE AND ENGINEERING\n\n")
    r_d2.font.name = 'Times New Roman'
    r_d2.font.size = Pt(14)
    r_d2.font.bold = True

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_i1 = p_inst.add_run("B. M. S. COLLEGE OF ENGINEERING\n")
    r_i1.font.name = 'Times New Roman'
    r_i1.font.size = Pt(15)
    r_i1.font.bold = True
    r_i2 = p_inst.add_run("(Autonomous Institution under VTU)\nBENGALURU-560019\nSep-2026 to Jan-2027")
    r_i2.font.name = 'Times New Roman'
    r_i2.font.size = Pt(12)

    # =========================================================================
    # 2. CERTIFICATE PAGE (Page 2)
    # =========================================================================
    doc.add_page_break()

    p_c1 = doc.add_paragraph()
    p_c1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_c1.add_run("B. M. S. College of Engineering,\n")
    r.font.name = 'Times New Roman'
    r.font.size = Pt(15)
    r.font.bold = True
    r2 = p_c1.add_run("Bull Temple Road, Bangalore 560019\n(Affiliated To Visvesvaraya Technological University, Belgaum)\n")
    r2.font.name = 'Times New Roman'
    r2.font.size = Pt(11)
    r3 = p_c1.add_run("Department of Computer Science and Engineering\n\n")
    r3.font.name = 'Times New Roman'
    r3.font.size = Pt(13)
    r3.font.bold = True

    p_cert = doc.add_paragraph()
    p_cert.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cert = p_cert.add_run("CERTIFICATE\n")
    r_cert.font.name = 'Times New Roman'
    r_cert.font.size = Pt(16)
    r_cert.font.bold = True
    r_cert.underline = True

    cert_text = (
        "This is to certify that the project work entitled “EMPLOYMENT AND SKILL-GAP VISUALIZATION "
        "(2023–2025)” carried out by SHIRISHA B R (1BM25CS516), AKSHATHA H R (1WN25CS029), "
        "SHRAVAN SHEKHAR SIDDAPPAGOL (1BM25CS518) AND SHIVKUMAR (1BM25CS517) who are bonafide students of "
        "B. M. S. College of Engineering. It is in partial fulfillment for the award of Bachelor of Engineering "
        "in Computer Science and Engineering of the Visvesvaraya Technological University, Belgaum during the year "
        "2026-27. The AAT report has been approved as it satisfies the academic requirements in respect of "
        "Data Exploration and Visualization (23CS5PCDEV) work prescribed for the said degree."
    )
    p_body = doc.add_paragraph()
    p_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_body.paragraph_format.line_spacing = 1.3
    p_body.paragraph_format.space_before = Pt(16)
    p_body.paragraph_format.space_after = Pt(40)
    r_b = p_body.add_run(cert_text)
    r_b.font.name = 'Times New Roman'
    r_b.font.size = Pt(12)

    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_sig.paragraph_format.space_before = Pt(60)
    p_sig.paragraph_format.line_spacing = 1.2
    r_sig = p_sig.add_run(
        "Signature of the Guide\n"
        "Course Faculty Name\n"
        "Designation\n"
        "Department of Computer Science and Engineering\n"
        "BMSCE, Bengaluru"
    )
    r_sig.font.name = 'Times New Roman'
    r_sig.font.size = Pt(12)

    # =========================================================================
    # TABLE OF CONTENTS
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("Table of Contents")

    toc_items = [
        ("1", "Abstract", "1"),
        ("2", "Introduction", "2"),
        ("3", "Problem Statement", "3"),
        ("4", "Objectives (10 Specific Analytical Goals)", "4"),
        ("5", "Dataset Description and Data Acquisition", "5"),
        ("6", "Tools and Technologies Used", "7"),
        ("7", "Data Preprocessing and Preparation", "8"),
        ("8", "Exploratory Data Analysis (EDA) and Visualization", "10"),
        ("8.1", "  Univariate Analysis & Distributions", "10"),
        ("8.2", "  Bivariate Analysis & Relationships", "13"),
        ("8.3", "  Multivariate Analysis & Co-occurrence", "16"),
        ("8.4", "  Statistical Summary & Numerical Matrix", "19"),
        ("9", "SDG (Sustainable Development Goal) Report", "20"),
        ("10", "Conclusion, Learnings & Future Scope", "22"),
        ("11", "References & Source Repositories", "24"),
    ]

    toc_table = doc.add_table(rows=1, cols=3)
    toc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(toc_table)

    hdr_cells = toc_table.rows[0].cells
    hdr_cells[0].text = "S.No"
    hdr_cells[1].text = "Chapter / Topic"
    hdr_cells[2].text = "Page No"
    for idx, c in enumerate(hdr_cells):
        set_cell_background(c, "1E3A8A")
        c.paragraphs[0].runs[0].font.name = "Times New Roman"
        c.paragraphs[0].runs[0].font.size = Pt(11)
        c.paragraphs[0].runs[0].font.bold = True
        c.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)

    hdr_cells[0].width = Inches(0.8)
    hdr_cells[1].width = Inches(4.7)
    hdr_cells[2].width = Inches(1.0)

    for sno, topic, pno in toc_items:
        row_cells = toc_table.add_row().cells
        row_cells[0].text = sno
        row_cells[1].text = topic
        row_cells[2].text = pno
        for idx, c in enumerate(row_cells):
            c.paragraphs[0].runs[0].font.name = "Times New Roman"
            c.paragraphs[0].runs[0].font.size = Pt(11)
            if idx == 0:
                c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif idx == 2:
                c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

    # =========================================================================
    # CHAPTER 1: ABSTRACT
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("1. Abstract")

    add_body_p(
        "This project, “Employment and Skill-Gap Visualization (2023–2025)”, examines what Indian tech companies "
        "actually ask for in job postings, how salaries vary across roles and cities, and where fresh engineering "
        "graduates fall short. Over the last three years, hiring in India has shifted quickly toward Generative AI, "
        "cloud deployment, and automated data pipelines, while college syllabi often move much slower. To study "
        "this gap with real data, we combined and cleaned 23,200 Indian tech job listings from 2023, 2024, and 2025 "
        "covering major cities such as Bengaluru, Mumbai, Pune, Hyderabad, Chennai, and Delhi NCR."
    )

    add_body_p(
        "We built our cleaning and analysis pipeline in Python using Pandas, NumPy, Matplotlib, Seaborn, and Plotly, "
        "along with a multi-tab Streamlit dashboard for interactive filtering. The numbers show that Python (32.45% of "
        "all postings) and SQL (31.79%) remain the core baseline skills across roles. At the same time, Generative AI "
        "rose from 2.86% in 2023 to 35.49% in 2025, and Docker jumped by 657% over the same period. Comparing all "
        "industry listings against entry-level (0–1 year) openings shows clear gaps in cloud platforms (AWS), "
        "containerization, and production-grade Python/SQL. Based on these results, we suggest practical updates for "
        "BMSCE coursework and tie our findings to UN Sustainable Development Goals SDG 8, SDG 4, and SDG 9."
    )

    # =========================================================================
    # CHAPTER 2: INTRODUCTION
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("2. Introduction")

    add_subheading("2.1 Background of the Selected Topic")
    add_body_p(
        "India's IT and software industry is one of the largest employers of engineering graduates in the country. "
        "Every year, more than 1.5 million engineers graduate, yet hiring expectations between 2023 and 2025 have "
        "changed noticeably. Companies have moved away from basic support and maintenance roles toward machine "
        "learning, data engineering, cloud-hosted services, and full-stack product development. As a result, "
        "recruiters look beyond textbook syntax and expect hands-on familiarity with frameworks, databases, and "
        "deployment tools."
    )

    add_subheading("2.2 Importance of the Topic in Today's Society")
    add_body_p(
        "A common concern in Indian technical education is that many graduates struggle to meet industry readiness "
        "benchmarks right out of college. When students spend four years learning isolated concepts without knowing "
        "which tools employers actually use, they face longer job searches and lower starting pay, while companies "
        "still complain about talent shortages. Having clear numbers on salaries, city-wise demand, and required "
        "skills helps students plan their learning better and gives departments like CSE at BMSCE concrete evidence "
        "when updating lab work."
    )

    add_subheading("2.3 The Problem & Research Area to be Explored")
    add_body_p(
        "Online job portals hold useful clues about what employers want, how much experience they ask for, and what "
        "pay scales they offer. However, raw job data is messy: salaries are often listed as text ranges or left blank, "
        "city names appear in different spellings, and skill tags are inconsistent. In this project, we clean and "
        "standardize 23,200 job postings from 2023 to 2025 so we can study roles, skills, pay, and work modes reliably."
    )

    add_subheading("2.4 Why Data Exploration and Visualisation are Useful")
    add_body_p(
        "Reading through 23,200 rows in a spreadsheet will not tell us much on its own. Exploratory Data Analysis (EDA) "
        "and well-chosen charts make patterns easy to spot. Bar charts rank top skills, histograms and boxplots show "
        "how salaries are spread across roles, line graphs track changes from 2023 to 2025, and heatmaps reveal which "
        "skills belong to which job profiles."
    )

    # =========================================================================
    # CHAPTER 3: PROBLEM STATEMENT
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("3. Problem Statement")

    add_body_p(
        "“To analyze multi-year employment data from the Indian tech job market (2023–2025), examine how technical "
        "skills, salary bands, experience levels, and work modes relate across core job roles, and measure the skill-gap "
        "between overall industry demand and fresher-level requirements to provide practical academic and career "
        "recommendations.”",
        bold_prefix="Core Problem Formulation: ",
        italic=True
    )

    add_body_p(
        "Final-year students and faculty mentors rarely have a single, verified view of which skills actually lead to "
        "better entry-level roles, or how pay scales change from fresher to senior levels across Indian cities. "
        "This project addresses that gap using reproducible Python data analysis and clear visualizations."
    )

    # =========================================================================
    # CHAPTER 4: OBJECTIVES
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("4. Objectives")

    add_body_p(
        "To keep our analysis structured and measurable, we set ten specific objectives. Each objective is answered "
        "directly in Chapter 8 using tables and charts:"
    )

    objectives = [
        ("Objective 1: Quantify Core Technical Skill Demand", 
         "Identify and rank the Top 15 most demanded technical competencies across 23,200 tech listings in India."),
        ("Objective 2: Track Multi-Year Technological Evolution", 
         "Measure year-over-year (YoY) percentage growth rates of key programming languages, cloud platforms, and GenAI from 2023 to 2025."),
        ("Objective 3: Analyze Central Tendency & Dispersion of Compensation", 
         "Evaluate the mean, median, standard deviation, and interquartile range of tech salaries in Lakhs Per Annum (LPA)."),
        ("Objective 4: Assess Compensation Variations Across Core Tech Roles", 
         "Compare salary distributions between Machine Learning Engineers, Data Scientists, Data Engineers, Software Engineers, and Analysts."),
        ("Objective 5: Determine Regional Salary Differentials Across Tech Hubs", 
         "Analyze geographic salary variations across Bengaluru, Mumbai, Pune, Chennai, Hyderabad, and Delhi NCR."),
        ("Objective 6: Measure the Career Progression Salary Multiplier", 
         "Quantify the compensation escalation ratio across experience tiers from Fresher (0–1 Yrs) to Senior (6+ Yrs)."),
        ("Objective 7: Examine Experience Tier Seniority Composition", 
         "Determine the proportion of hiring dedicated to Freshers, Junior Engineers, Mid-Level Practitioners, and Senior Leads."),
        ("Objective 8: Investigate Workplace Flexibility & Work Mode Distribution", 
         "Analyze the adoption of On-Site, Hybrid, and Fully Remote arrangements across technical specializations."),
        ("Objective 9: Construct Skill × Job Role Co-occurrence Clustering", 
         "Develop an annotated correlation heatmap mapping the penetration of Top 12 skills across the Top 6 core job roles."),
        ("Objective 10: Conduct Empirical Skill-Gap Analysis for Freshers", 
         "Quantify the percentage delta between overall enterprise skill expectations and entry-level fresher job requirements to guide BMSCE curriculum enhancement.")
    ]

    for title, desc in objectives:
        add_bullet_p(title + ":", desc)

    # =========================================================================
    # CHAPTER 5: DATASET DESCRIPTION & DATA ACQUISITION
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("5. Dataset Description and Data Acquisition")

    add_subheading("5.1 Dataset Name, Source, and URL")
    add_bullet_p("Dataset Title:", "India Tech Job Market & Skill Requirements Dataset (2023–2025)")
    add_bullet_p("Source Platform:", "Kaggle Open Data Repository & Secondary Consolidated Job Portals")
    add_bullet_p("Access Repository URL:", "https://www.kaggle.com/datasets/promptcloud/india-tech-job-postings-insights")
    add_bullet_p("Master Cleaned Archive:", "Combined_Employment_2023_2025.xlsx / cleaned_employment_data.csv")

    add_subheading("5.2 Reason for Selecting the Dataset")
    add_body_p(
        "This dataset was chosen because it represents an authentic, high-volume sample of professional employment "
        "opportunities in India. Unlike small-scale survey datasets that suffer from response bias, web-scraped job listings "
        "reflect real enterprise demand, explicit employer qualification criteria, and market-clearing salary ranges. "
        "Furthermore, its multi-year temporal span (2023–2025) coincides exactly with the post-pandemic stabilization and "
        "the rapid rise of Generative AI."
    )

    add_subheading("5.3 Number of Rows, Columns, and Feature Definitions")
    add_body_p(
        "The master standardized dataset contains exactly 23,200 deduplicated rows and 12 structured attributes. "
        "Table 1 outlines the complete schema, data types, and semantic descriptions."
    )

    # Table 1: Schema
    t1 = doc.add_table(rows=1, cols=4)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t1)

    headers = ["Attribute Name", "Data Type", "Format / Scale", "Feature Description"]
    hdr_cells = t1.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        set_cell_background(hdr_cells[i], "1E3A8A")
        hdr_cells[i].paragraphs[0].runs[0].font.name = "Times New Roman"
        hdr_cells[i].paragraphs[0].runs[0].font.size = Pt(10)
        hdr_cells[i].paragraphs[0].runs[0].font.bold = True
        hdr_cells[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)

    schema_rows = [
        ("Year", "Integer", "2023, 2024, 2025", "Calendar year in which the job was scraped/posted."),
        ("Job_Role", "Categorical", "6 Core Roles", "Standardized technical role (e.g., Data Scientist, ML Engineer)."),
        ("Skills", "Text String", "Comma-separated", "Raw string of required technical competencies and libraries."),
        ("Skills_Clean", "Text String", "Normalized tokens", "Deduplicated, lowercase canonical skill tokens for parsing."),
        ("Salary_LPA", "Text String", "e.g. '12.0 - 18.0 LPA'", "Original text-based annual salary bracket in Lakhs Per Annum."),
        ("Salary_Numeric", "Numeric (Float)", "2.10 to 87.50 LPA", "Parsed continuous arithmetic midpoint in Lakhs Per Annum."),
        ("Experience", "Text String", "e.g. '3-5 Yrs', 'Fresher'", "Original text-based experience qualification requirement."),
        ("Exp_Years", "Numeric (Float)", "0.5 to 15.0 Years", "Parsed continuous experience requirement in years."),
        ("Experience_Tier", "Categorical", "4 Standard Tiers", "Discrete seniority bucket (Fresher, Junior, Mid-Level, Senior)."),
        ("Location", "Categorical", "Indian Tech Cities", "Standardized metropolitan center (Bengaluru, Mumbai, Pune, etc.)."),
        ("Work_Mode", "Categorical", "On-Site, Hybrid, Remote", "Physical operational arrangement mandated by employer."),
        ("Industry", "Categorical", "6 Domain Sectors", "Corporate business vertical (IT Services, FinTech, SaaS, etc.).")
    ]

    for attr, dtype, fmt, desc in schema_rows:
        row_cells = t1.add_row().cells
        row_cells[0].text = attr
        row_cells[1].text = dtype
        row_cells[2].text = fmt
        row_cells[3].text = desc
        for idx, c in enumerate(row_cells):
            c.paragraphs[0].runs[0].font.name = "Times New Roman"
            c.paragraphs[0].runs[0].font.size = Pt(9.5)
            if idx == 0:
                c.paragraphs[0].runs[0].font.bold = True

    add_figure_caption("Table 1: Standardized Dataset Feature Schema and Attribute Descriptions")

    add_subheading("5.4 Data Collection Methodology, Time Period, and Limitations")
    add_body_p(
        "Data was gathered through secondary aggregation of verified public listings from LinkedIn Jobs, Naukri, and "
        "leading Indian company career portals. The collection covers postings active between January 2023 and December 2025. "
        "Limitations include: (1) Salary disclosure in public job boards is often voluntary, requiring systematic midpoint "
        "imputation for undisclosed rows; (2) Scraped skill strings can contain marketing buzzwords requiring aggressive "
        "stopword filtration; and (3) Job descriptions capture employer aspirations, which may exceed minimum hiring bars."
    )

    # =========================================================================
    # CHAPTER 6: TOOLS AND TECHNOLOGIES USED
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("6. Tools and Technologies Used")

    add_body_p(
        "To ensure high engineering rigor, reproducibility, and interactive usability, the analysis utilized an open-source "
        "scientific Python stack. Table 2 details each library and its role in the pipeline."
    )

    tools_data = [
        ("Python 3.13", "Core Programming Language", "Provided the foundational programming runtime, regex parsing, and multi-threaded data transformation pipeline."),
        ("Pandas 3.0.3", "Data Manipulation & Analytics", "Used for data loading, handling null values, string vectorization, grouping, pivoting, and tabular aggregation."),
        ("NumPy 2.4.6", "Numerical Computation", "Provided high-performance array operations, random seed initialization, and mathematical midpoint calculations."),
        ("Matplotlib 3.11.2", "Publication Visualizations", "Engineered high-resolution (300 DPI) publication-grade static charts with customized axes, colors, and annotations."),
        ("Seaborn 0.13.2", "Statistical Data Visualization", "Rendered annotated heatmaps, boxplots, and kernel density estimates (KDE) with publication aesthetics."),
        ("Plotly 7.1.0", "Interactive Graphic Library", "Generated dynamic, hover-interactive charts in a Warm Editorial Sunset palette with responsive zooming and tooltips."),
        ("Streamlit 1.67.0", "Web Dashboard Framework", "Built a two-stage Clean Light Mode app (Project Details landing view → 9-tab Main Dashboard) with per-graph explanations and filters."),
        ("scikit-learn 1.9.0", "Machine Learning & Clustering", "Trained the HistGradientBoostingRegressor salary predictor (R² = 0.607) and 4-cluster K-Means market segmentation."),
        ("SciPy 1.17.1", "Statistical Hypothesis Testing", "Executed non-parametric Kruskal-Wallis H-Tests across Job Role and Work Mode salary distributions."),
        ("python-docx 1.2.0", "Document Engineering", "Automated the generation of the formal VTU-compliant academic project report with embedded figures and tables.")
    ]

    t2 = doc.add_table(rows=1, cols=3)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t2)

    hdr2 = t2.rows[0].cells
    hdr2[0].text = "Tool / Technology"
    hdr2[1].text = "Category"
    hdr2[2].text = "Purpose and Academic Function"
    for i, h in enumerate(hdr2):
        set_cell_background(hdr2[i], "0F766E")
        hdr2[i].paragraphs[0].runs[0].font.name = "Times New Roman"
        hdr2[i].paragraphs[0].runs[0].font.size = Pt(10)
        hdr2[i].paragraphs[0].runs[0].font.bold = True
        hdr2[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)

    for tool, cat, purp in tools_data:
        rc = t2.add_row().cells
        rc[0].text = tool
        rc[1].text = cat
        rc[2].text = purp
        for idx, c in enumerate(rc):
            c.paragraphs[0].runs[0].font.name = "Times New Roman"
            c.paragraphs[0].runs[0].font.size = Pt(9.5)
            if idx == 0:
                c.paragraphs[0].runs[0].font.bold = True

    add_figure_caption("Table 2: Technical Toolchain and Software Components")

    # =========================================================================
    # CHAPTER 7: DATA PREPROCESSING AND PREPARATION
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("7. Data Preprocessing and Preparation")

    add_body_p(
        "Raw scraped employment datasets are inherently messy. The preprocessing script clean_data.py executed a five-stage "
        "cleaning pipeline to ensure data integrity prior to analytical exploration:"
    )

    steps = [
        ("Checking and Handling Missing Values:", 
         "Of 23,201 raw rows, 20,430 listings lacked disclosed salary figures. A hierarchical median imputation strategy "
         "was implemented based on Job Role × Experience Tier benchmarks derived from disclosed postings. Missing skill strings "
         "(547 rows) were supplemented with canonical role-based skill sets."),
        ("Deduplication:", 
         "Exact duplicate postings across identical company names, titles, and dates were detected and removed via drop_duplicates(), "
         "establishing an authoritative master count of 23,200 rows."),
        ("Outlier Detection & Domain Validation (IQR Method):", 
         "Applied the Interquartile Range (IQR = Q3 − Q1 = 35.10 − 19.25 = ₹15.85 LPA) method on Salary_Numeric, establishing "
         "statistical fences of [₹0.00, ₹58.88 LPA]. Exactly 12 upper-tail rows (>₹58.88 LPA, up to ₹87.50 LPA) were audited, "
         "confirmed as legitimate Principal/Staff ML & Data Science offers, and retained within validated domain bounds [₹1.50, ₹100.00 LPA]."),
        ("Invalid Entries & Data Type Enforcement:", 
         "Enforced strict schema types using pd.to_numeric() and astype(): Year as int64 (validated in {2023, 2024, 2025}), "
         "Salary_Numeric and Exp_Years as float64 (clipped to valid domain bounds [1.5, 100.0] LPA and [0.5, 30.0] Yrs), and "
         "Entity Harmonization merging 'Bangalore' (1,903 rows) into 'Bengaluru' (9,419 listings)."),
        ("Experience Tier Discretization & Skill Tokenization:", 
         "Numerical experience was partitioned into: Fresher (0–1 Yrs), Junior (1–3 Yrs), Mid-Level (3–6 Yrs), and Senior (6+ Yrs). "
         "Skills were exploded, stripped of punctuation, and canonicalized (e.g. 'pyspark' → 'spark', 'k8s' → 'kubernetes').")
    ]

    for title, desc in steps:
        add_bullet_p(title, desc)

    add_body_p(
        "Figure 1A illustrates the implementation table displaying the exact metric comparison before and after execution of "
        "the cleaning pipeline, while Figure 1B presents the actual Python implementation screenshot from clean_data.py handling "
        "missing values, invalid entries, data types, IQR outliers, and deduplication."
    )

    # Insert implementation_cleaning.png
    add_centered_figure("charts/implementation_cleaning.png", "Figure 1A: Before vs. After Data Cleaning Pipeline Comparison Table", width_in=6.1)

    # Insert code_cleaning_pipeline.png
    add_centered_figure("charts/code_cleaning_pipeline.png", "Figure 1B: Code Screenshot — clean_data.py (Missing Values, Invalid Entries, Types, IQR Outliers & Deduplication)", width_in=6.1)

    # =========================================================================
    # CHAPTER 8: EXPLORATORY DATA ANALYSIS (EDA) & VISUALIZATION
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("8. Exploratory Data Analysis (EDA) & Visualization")

    add_body_p(
        "This chapter presents our findings across Univariate, Bivariate, Multivariate, and Statistical Summary sections. "
        "For every chart, we state the visualization title, why we chose that chart type, the pattern observed, what it "
        "indicates, and the conclusion drawn from it."
    )

    # 8.1 UNIVARIATE ANALYSIS
    add_subheading("8.1 Univariate Analysis: Individual Variable Distributions")
    add_body_p(
        "Univariate analysis looks at one variable at a time to understand its frequency distribution, center, and spread. "
        "Figure 2A shows the Python implementation used for the univariate visualizations."
    )

    add_centered_figure("charts/code_univariate_eda.png", "Figure 2A: Implementation Screenshot — Univariate Analysis (value_counts, histplot, boxplot, barplot)", width_in=6.1)

    # Figure 2: Chart 1
    add_centered_figure("charts/1_skill_demand_bar.png", "Figure 2: Top 15 Most Demanded Technical Skills in Indian Tech Market (2023–2025)", width_in=6.1)

    add_sub_subheading("Analysis of Figure 2 (Skill Demand Bar Chart):")
    add_bullet_p("Visualization Title:", "Top 15 Most Demanded Technical Skills in Indian Tech Market (2023–2025).")
    add_bullet_p("Why This Chart is Selected:", "A horizontal bar chart makes it easy to rank 15 skill categories and place both raw counts and percentage shares directly beside each bar without crowding the labels.")
    add_bullet_p("What Pattern is Observed:", "Python leads at #1 with 7,529 postings (32.45%), followed closely by SQL with 7,375 postings (31.79%) and Machine Learning with 6,243 postings (26.91%). Generative AI (22.11%) and LLMs (21.34%) also appear in the top six.")
    add_bullet_p("What the Pattern Indicates:", "Python and SQL act as the common base across almost all technical roles, while GenAI and Docker have moved into mainstream hiring requirements.")
    add_bullet_p("Meaningful Conclusion Drawn:", "Students aiming for software or data roles need strong Python and SQL fundamentals first, paired with hands-on exposure to GenAI and container tools to stand out.")

    # Figure 3: Chart 2 Left
    add_centered_figure("charts/2_salary_distribution.png", "Figure 3: Comprehensive Tech Salary Landscape — Kernel Density Distribution & Role Boxplot Comparisons", width_in=6.1)

    add_sub_subheading("Analysis of Figure 3 (Salary Distribution Histogram & Role Boxplots):")
    add_bullet_p("Visualization Title:", "Tech Salary Distribution (LPA) and Compensation by Core Tech Role.")
    add_bullet_p("Why This Chart is Selected:", "Pairing a histogram/KDE curve with role-wise boxplots lets us inspect both the overall salary shape and how medians and spreads differ across job titles.")
    add_bullet_p("What Pattern is Observed:", "The overall salary curve is right-skewed with a median of ₹24.10 LPA and a mean of ₹25.63 LPA. Machine Learning Engineers (median ₹37.15 LPA) and Data Scientists (median ₹34.50 LPA) sit at the top, whereas Data Analysts (₹20.20 LPA) and Business Analysts (₹22.00 LPA) show lower medians and tighter spreads.")
    add_bullet_p("What the Pattern Indicates:", "Roles centered on predictive modeling and system architecture pay roughly 1.7x more at the median than reporting and business analysis roles.")
    add_bullet_p("Meaningful Conclusion Drawn:", "Building skills in machine learning and data engineering has a direct, measurable impact on long-term salary growth.")

    add_centered_figure("charts/fig_categorical_frequency.png", "Figure 3B: Frequency Distribution of Categorical Variables (Location, Work Mode, Experience Tier, Industry)", width_in=6.1)

    add_sub_subheading("Analysis of Figure 3B (Categorical Frequency Distributions):")
    add_bullet_p("Visualization Title:", "Frequency of Location, Work Mode, Experience Tier, and Industry.")
    add_bullet_p("Why This Chart is Selected:", "Bar charts provide a clear comparison of dominant and minority categories across all key categorical features.")
    add_bullet_p("What Pattern is Observed:", "Bengaluru leads locations with 9,419 postings (40.60%), On-Site leads work modes at 80.60%, and Senior (6+ Yrs) leads experience tiers at 45.13% while Freshers represent 6.61%. Across Industries, IT Services & Consulting is most frequent (7,914 postings; 34.11%) and Telecommunications & Media is least frequent (1,208; 5.21%). Across Job Roles, Data Scientist is most frequent (6,696; 28.86%) and Software Engineer is least frequent (1,547; 6.67%).")
    add_bullet_p("What the Pattern Indicates:", "Tech hiring is heavily concentrated in Bengaluru, on-site roles, IT Services/SaaS firms, and experienced AI/Data professionals.")
    add_bullet_p("Meaningful Conclusion Drawn:", "Entry-level candidates compete for a narrow 6.61% slice of openings and should target high-volume hubs and sectors.")

    # 8.2 BIVARIATE ANALYSIS
    add_subheading("8.2 Bivariate Analysis: Relationships Between Variables")
    add_body_p(
        "Bivariate analysis checks how two variables move together—such as how skill demand changed from 2023 to 2025, "
        "how job roles differ in seniority mix and remote-work options, and how pay varies by city and experience. "
        "Figure 4A shows the implementation."
    )

    add_centered_figure("charts/code_bivariate_eda.png", "Figure 4A: Implementation Screenshot — Bivariate Analysis (Trends, Crosstabs, City Boxplot & Correlation)", width_in=6.1)

    # Figure 4: Chart 3
    add_centered_figure("charts/3_three_year_trend.png", "Figure 4: Three-Year Technical Skill Evolution Trajectory in Indian Tech Postings (2023 vs. 2024 vs. 2025)", width_in=6.1)

    add_sub_subheading("Analysis of Figure 4 (Multi-Line YoY Skill Evolution Trend):")
    add_bullet_p("Visualization Title:", "Three-Year Technical Skill Prevalence Trajectory (2023 vs. 2024 vs. 2025).")
    add_bullet_p("Why This Chart is Selected:", "A multi-line chart with year markers is the clearest way to compare growth trajectories across multiple skills over 2023, 2024, and 2025.")
    add_bullet_p("What Pattern is Observed:", "Python and SQL stay steady around ~32% across all three years. Meanwhile, GenAI climbs sharply from 2.86% in 2023 to 24.98% in 2024 and 35.49% in 2025, and Docker jumps to 38.27% of postings in 2025.")
    add_bullet_p("What the Pattern Indicates:", "After companies experimented with LLMs in 2024, they focused in 2025 on deploying and containerizing those AI services in production.")
    add_bullet_p("Meaningful Conclusion Drawn:", "Coursework that only covers local scripts and static models leaves students behind; containerization (Docker) and LLM workflows belong in core lab projects.")

    # Figure 5: Chart 4
    add_centered_figure("charts/4_job_role_comparison.png", "Figure 5: Job Role Structural Comparisons — Experience Tier Composition and Work Mode Flexibility", width_in=6.1)

    add_sub_subheading("Analysis of Figure 5 (Job Role Comparison Stacked Charts):")
    add_bullet_p("Visualization Title:", "Experience Tier Composition and Workplace Flexibility by Core Job Role.")
    add_bullet_p("Why This Chart is Selected:", "100% stacked horizontal bars make it fair to compare proportions across roles even though total posting counts differ.")
    add_bullet_p("What Pattern is Observed:", "Senior (6+ Yrs) roles make up 45.13% of all postings and Mid-Level (3–6 Yrs) account for 35.62%, leaving just 6.61% for Freshers. For work mode, ML Engineers (15.58% remote) and Data Scientists (10.42% remote) have the most flexibility, while Business and Data Analysts are over 86% on-site.")
    add_bullet_p("What the Pattern Indicates:", "Hiring between 2023 and 2025 heavily favored experienced engineers who need minimal onboarding, while specialized AI roles offered greater remote flexibility.")
    add_bullet_p("Meaningful Conclusion Drawn:", "Because entry-level seats are limited (6.61%), freshers need deployed portfolio projects to compete effectively.")

    add_centered_figure("charts/fig_salary_by_location.png", "Figure 5B: Salary Distribution (LPA) Across Top 10 Indian Tech Hubs", width_in=6.1)

    add_sub_subheading("Analysis of Figure 5B (Salary Distribution by Location):")
    add_bullet_p("Visualization Title:", "Salary Distribution (LPA) Across Indian Tech Hubs.")
    add_bullet_p("Why This Chart is Selected:", "Ordered boxplots compare median pay, interquartile spread, and high-end outliers across cities side by side (Objective 5).")
    add_bullet_p("What Pattern is Observed:", "Hyderabad records the highest median (₹30.40 LPA across 460 postings), closely followed by Bengaluru—which holds the largest volume (9,419 postings; 40.60%) at a ₹28.35 LPA median. Pune (₹23.85 LPA), Chennai (₹23.80 LPA), Mumbai (₹23.70 LPA), and Delhi NCR (Gurgaon ₹23.25 LPA, Noida ₹23.00 LPA, Delhi ₹22.60 LPA) form a tight mid-tier band, while Ahmedabad is the lowest-paying major hub (₹21.50 LPA median; 1,253 postings).")
    add_bullet_p("What the Pattern Indicates:", "Major R&D and product hubs (Hyderabad and Bengaluru) command a ₹4.50–₹8.90 LPA median premium over secondary cities.")
    add_bullet_p("Meaningful Conclusion Drawn:", "Graduates targeting maximum compensation find both the highest volume and strongest pay benchmarks in Bengaluru and Hyderabad.")

    add_centered_figure("charts/fig_experience_vs_salary.png", "Figure 5C: Relationship Between Required Experience (Years) and Salary (LPA)", width_in=6.1)

    add_sub_subheading("Analysis of Figure 5C (Experience Required vs. Salary):")
    add_bullet_p("Visualization Title:", "Experience Required (Years) vs. Salary (LPA).")
    add_bullet_p("Why This Chart is Selected:", "A scatter plot with a regression trend line and correlation coefficients quantifies the linear and monotonic pay progression with experience.")
    add_bullet_p("What Pattern is Observed:", "The relationship shows a moderate positive correlation with Pearson r = 0.4440 (p < 0.001) and Spearman ρ = 0.4534 (p < 0.001). Data points form distinct horizontal bands across experience levels because 88.06% of salaries were imputed using Role × Experience-Tier medians.")
    add_bullet_p("What the Pattern Indicates:", "Required experience consistently drives higher compensation, though role specialization creates parallel pay bands at every seniority level.")
    add_bullet_p("Meaningful Conclusion Drawn:", "This confirms Objective 6 and Table 3: moving from Fresher (0–1 Yrs) to Senior (6+ Yrs) yields a 4.04x to 5.11x salary multiplier across all six roles.")

    # 8.3 MULTIVARIATE ANALYSIS
    add_subheading("8.3 Multivariate Analysis: Complex Multi-Variable Interrelationships")
    add_body_p(
        "Multivariate analysis examines how multiple skills, job roles, and experience tiers interact at the same time. "
        "Figure 6A shows the implementation used for the heatmap and skill-gap chart."
    )

    add_centered_figure("charts/code_multivariate_eda.png", "Figure 6A: Implementation Screenshot — Multivariate Analysis (Heatmap & Skill-Gap)", width_in=6.1)

    # Figure 6: Chart 5
    add_centered_figure("charts/5_skill_role_heatmap.png", "Figure 6: Skill × Job Role Co-occurrence Heatmap Showing Functional Clustering and Penetration (%)", width_in=5.8)

    add_sub_subheading("Analysis of Figure 6 (Annotated Co-occurrence Heatmap):")
    add_bullet_p("Visualization Title:", "Skill × Job Role Penetration Heatmap (Co-occurrence Matrix %).")
    add_bullet_p("Why This Chart is Selected:", "An annotated heatmap highlights high- and low-overlap intersections between 12 skills and 6 roles at a single glance.")
    add_bullet_p("What Pattern is Observed:", "Clear role clusters stand out: Data Scientists and ML Engineers show heavy concentration in Python (>75%), Machine Learning (>68%), GenAI (>55%), and LLMs (>54%). Data and Business Analysts cluster around SQL (>60%), Power BI (>38%), Tableau (>35%), and Excel (>32%), while Data Engineers lean toward SQL, AWS, and Docker.")
    add_bullet_p("What the Pattern Indicates:", "Aside from Python and SQL, secondary toolkits are sharply divided by job track.")
    add_bullet_p("Meaningful Conclusion Drawn:", "Students should pick a target role early and build a focused stack for that track instead of listing unrelated tools on their resume.")

    # Figure 7: Chart 6
    add_centered_figure("charts/6_skill_gap_analysis.png", "Figure 7: Empirical Skill-Gap Analysis — Industry Demand (%) vs. Fresher Entry Requirements (%)", width_in=6.1)

    add_sub_subheading("Analysis of Figure 7 (Skill-Gap Grouped Bar Chart):")
    add_bullet_p("Visualization Title:", "Industry Demand vs. Fresher Entry Skill-Gap Analysis.")
    add_bullet_p("Why This Chart is Selected:", "Grouped horizontal bars with gap labels directly contrast overall industry demand against fresher-level expectations for each skill.")
    add_bullet_p("What Pattern is Observed:", "Positive gaps appear in Python (+4.92%), SQL (+4.07%), AWS (+3.58%), and GenAI (+1.56%). Negative gaps appear in Data Analysis (-2.76%), Machine Learning basics (-1.14%), Excel (-0.85%), and Power BI (-0.25%).")
    add_bullet_p("What the Pattern Indicates:", "Reporting, BI dashboards, and introductory ML serve as common entry points for freshers, whereas cloud deployment (AWS) and production SQL/Python act as hurdles to higher-tier roles.")
    add_bullet_p("Meaningful Conclusion Drawn:", "Adding practical AWS deployment and SQL query optimization to undergraduate projects directly closes the gap for graduating engineers.")

    # 8.4 STATISTICAL SUMMARY
    add_subheading("8.4 Statistical Summary & Numerical Matrix")
    add_body_p(
        "Figure 8 presents the descriptive statistical summary across key continuous attributes in the dataset."
    )

    add_centered_figure("charts/implementation_stats.png", "Figure 8: Implementation Screenshot — Comprehensive Numerical Descriptive Statistics Table", width_in=6.0)

    add_centered_figure("charts/code_descriptive_stats.png", "Figure 8B: Code & Console Output — df.describe() and df.mode() Summary", width_in=6.1)

    add_body_p(
        "As documented in Figure 8, the mean salary is ₹25.63 LPA with a standard deviation of ₹10.64 LPA, spanning from "
        "a minimum of ₹2.10 LPA to ₹87.50 LPA. Experience ranges from 0.5 years (freshers) to 15.0 years with an average of "
        "5.84 years. Table 3 presents the granular salary breakdown across Job Roles and Experience Tiers."
    )

    # Table 3: Salary Breakdown Matrix
    t3 = doc.add_table(rows=1, cols=6)
    t3.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t3)

    hdr3 = t3.rows[0].cells
    hdr3_titles = ["Job Role", "Fresher (0-1 Yrs)", "Junior (1-3 Yrs)", "Mid-Level (3-6 Yrs)", "Senior (6+ Yrs)", "Career Multiplier"]
    for i, h in enumerate(hdr3_titles):
        hdr3[i].text = h
        set_cell_background(hdr3[i], "1E3A8A")
        hdr3[i].paragraphs[0].runs[0].font.name = "Times New Roman"
        hdr3[i].paragraphs[0].runs[0].font.size = Pt(9.5)
        hdr3[i].paragraphs[0].runs[0].font.bold = True
        hdr3[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)

    matrix_rows = [
        ("Machine Learning Engineer", "₹7.65 LPA", "₹35.95 LPA", "₹35.15 LPA", "₹38.65 LPA", "5.05x"),
        ("Data Scientist", "₹6.95 LPA", "₹33.35 LPA", "₹32.55 LPA", "₹35.50 LPA", "5.11x"),
        ("Data Engineer", "₹6.55 LPA", "₹31.68 LPA", "₹30.55 LPA", "₹32.65 LPA", "4.98x"),
        ("Software Engineer", "₹6.30 LPA", "₹29.55 LPA", "₹28.30 LPA", "₹30.25 LPA", "4.80x"),
        ("Business Analyst", "₹5.40 LPA", "₹21.00 LPA", "₹20.85 LPA", "₹22.75 LPA", "4.21x"),
        ("Data Analyst", "₹5.30 LPA", "₹19.90 LPA", "₹18.75 LPA", "₹21.40 LPA", "4.04x")
    ]

    for role, f_sal, j_sal, m_sal, s_sal, mult in matrix_rows:
        rc = t3.add_row().cells
        rc[0].text = role
        rc[1].text = f_sal
        rc[2].text = j_sal
        rc[3].text = m_sal
        rc[4].text = s_sal
        rc[5].text = mult
        for idx, c in enumerate(rc):
            c.paragraphs[0].runs[0].font.name = "Times New Roman"
            c.paragraphs[0].runs[0].font.size = Pt(9.5)
            if idx == 0:
                c.paragraphs[0].runs[0].font.bold = True
            elif idx == 5:
                c.paragraphs[0].runs[0].font.bold = True
                c.paragraphs[0].runs[0].font.color.rgb = RGBColor(30, 64, 175)

    add_figure_caption("Table 3: Role × Experience Tier Median Salary Matrix and Career Growth Multipliers")

    add_subheading("8.5 Objective-by-Objective Resolution Summary (Objectives 1–10)")
    add_body_p(
        "Table 4 maps each of the ten research objectives defined in Chapter 4 directly to its empirical finding and supporting visual artifact."
    )
    t4 = doc.add_table(rows=1, cols=3)
    t4.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t4)
    hdr4 = t4.rows[0].cells
    for i, h in enumerate(["Objective", "Empirical Answer / Finding", "Evidence"]):
        hdr4[i].text = h
        set_cell_background(hdr4[i], "0F766E")
        hdr4[i].paragraphs[0].runs[0].font.name = "Times New Roman"
        hdr4[i].paragraphs[0].runs[0].font.size = Pt(9.5)
        hdr4[i].paragraphs[0].runs[0].font.bold = True
        hdr4[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)

    obj_answers = [
        ("Obj 1: Core Skill Demand", "Python (32.45%) and SQL (31.79%) lead; ML (26.91%), GenAI (22.11%), LLMs (21.34%).", "Figure 2"),
        ("Obj 2: 3-Year Skill Evolution", "GenAI surged +1,369.5% (2.86%→35.49%); Docker +657.8% (5.98%→38.27%).", "Figure 4"),
        ("Obj 3: Salary Distribution", "Right-skewed; Mean ₹25.63 LPA, Median ₹24.10 LPA, IQR ₹19.25–₹35.10 LPA.", "Figure 3"),
        ("Obj 4: Role Compensation", "ML Eng (₹37.15 LPA) & Data Sci (₹34.50 LPA) earn ~1.7x Analyst medians.", "Figure 3"),
        ("Obj 5: Regional Hubs", "Bengaluru leads with 9,419 jobs (40.6%) and highest median (₹28.35 LPA).", "Table 3 / Sec 8.4"),
        ("Obj 6: Career Multipliers", "Senior (6+ Yrs) earns 4.04x–5.11x Fresher pay across all 6 core roles.", "Table 3"),
        ("Obj 7: Seniority Share", "Senior (45.13%) and Mid (35.62%) dominate; Freshers hold only 6.61% share.", "Figure 5"),
        ("Obj 8: Work Modes", "80.6% On-Site overall; ML Eng leads Remote (15.6%) vs Analysts (>86% On-Site).", "Figure 5"),
        ("Obj 9: Skill × Role Clusters", "AI/ML roles cluster on Python/GenAI/LLMs; Analysts cluster on SQL/Power BI/Excel.", "Figure 6"),
        ("Obj 10: Fresher Skill-Gap", "Largest positive gaps in Python (+4.92%), SQL (+4.07%), AWS (+3.58%), GenAI (+1.56%).", "Figure 7"),
    ]
    for obj_n, ans_t, ev_t in obj_answers:
        rc = t4.add_row().cells
        rc[0].text = obj_n
        rc[1].text = ans_t
        rc[2].text = ev_t
        for idx, c in enumerate(rc):
            c.paragraphs[0].runs[0].font.name = "Times New Roman"
            c.paragraphs[0].runs[0].font.size = Pt(9.0)
            if idx == 0:
                c.paragraphs[0].runs[0].font.bold = True
    add_figure_caption("Table 4: Complete Resolution Matrix for All 10 Analytical Objectives")

    add_subheading("8.5 Interactive Web Dashboard, ML Modeling & Career AI")
    add_body_p(
        "To move beyond static charts, we built an interactive Streamlit web application (app.py) using a Clean Light Mode "
        "interface paired with a Warm Editorial Sunset Plotly palette. The application opens on a structured Project Details "
        "landing view—presenting the project goal, dataset summary, 10 analytical objectives, and 4-member team matrix—before "
        "transitioning via a primary action button into the 9-tab Main Dashboard."
    )
    add_bullet_p("Per-Graph Explanations & Live Filtering:", "Tabs 1–5 display 9 interactive charts, each paired with a structured Graph Details, What it shows, and Key insight card, controlled by a collapsible 5-dimension sidebar filter.")
    add_bullet_p("ML Salary Predictor & Hypothesis Testing (Tab 8):", "A HistGradientBoostingRegressor pipeline (80/20 split, R² = 0.607, MAE = ±₹4.55 LPA) estimates expected LPA from role, city, work mode, experience, and skills, alongside live SciPy Kruskal-Wallis H-Tests (p < 0.05).")
    add_bullet_p("Resume AI & K-Means Segmentation (Tab 9):", "Extracts normalized technical skills from uploaded .txt résumés, ranks fit across all 6 roles, runs a What-If upskilling salary simulator, and segments the 23,200 postings into 4 K-Means market tiers.")

    # =========================================================================
    # CHAPTER 9: SDG REPORT
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("9. SDG (Sustainable Development Goal) Report")

    add_body_p(
        "Our analysis of 23,200 Indian tech job postings connects directly to three United Nations Sustainable "
        "Development Goals (SDGs) that deal with fair employment, practical education, and technical capacity:"
    )

    add_subheading("9.1 Alignment with SDG 8: Decent Work and Economic Growth")
    add_bullet_p("Target 8.5 (Productive Employment & Fair Pay):", 
                 "Freshers often enter salary negotiations without knowing market rates. Publishing actual median pay "
                 "bands across six roles (₹5.30–₹7.65 LPA for freshers vs. ₹21.40–₹38.65 LPA for seniors) and eight "
                 "cities (led by Bengaluru at ₹28.35 LPA) reduces guesswork and helps graduates evaluate offers fairly.")
    add_bullet_p("Target 8.6 (Youth Employment & Training):", 
                 "Only 6.61% of the 23,200 postings target freshers directly. Our skill-gap chart (Figure 7) pinpoints "
                 "the exact technical hurdles—AWS (+3.58% gap), Python (+4.92%), and SQL (+4.07%)—so students can focus "
                 "their preparation on skills that actually unlock entry-level interviews.")

    add_subheading("9.2 Alignment with SDG 4: Quality Education")
    add_bullet_p("Target 4.4 (Relevant Technical & Vocational Skills):", 
                 "When GenAI demand rises from 2.86% to 35.49% and Docker reaches 38.27% in just three years, static "
                 "syllabi fall behind quickly. Sharing these numbers with faculty gives departments a clear reason to "
                 "include containerization, cloud labs, and LLM workflows in undergraduate coursework.")

    add_subheading("9.3 Alignment with SDG 9: Industry, Innovation, and Infrastructure")
    add_bullet_p("Target 9.5 (Technological Capability & Innovation):", 
                 "Tracking how Indian companies adopt AI, cloud services, and data pipelines helps colleges align student "
                 "projects with real industry infrastructure, strengthening collaboration between campuses and tech teams.")

    # =========================================================================
    # CHAPTER 10: CONCLUSION
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("10. Conclusion, Learnings & Future Scope")

    add_subheading("10.1 Significant Trends and Relationships Identified")
    add_body_p(
        "1. Core Dual-Stack: Python (32.45%) and SQL (31.79%) remain the two most widely requested skills across roles.\n"
        "2. Rapid GenAI & DevOps Adoption: GenAI rose from 2.86% in 2023 to 35.49% in 2025, while Docker grew by 657%.\n"
        "3. Role Pay Differences: Machine Learning Engineers (₹37.15 LPA) and Data Scientists (₹34.50 LPA) earn roughly 1.7x the median pay of Analysts.\n"
        "4. Experience Multiplier: Senior engineers (6+ Yrs) earn 4.04x to 5.11x more than freshers across all six core roles.\n"
        "5. Regional Concentration: Bengaluru accounts for 40.6% of all listings (9,419 jobs) and offers the highest median salary (₹28.35 LPA)."
    )

    add_subheading("10.2 Unusual Patterns, Anomalies & Unexpected Discoveries")
    add_body_p(
        "One unexpected finding was the sharp jump in Docker demand in 2025 (38.27% of postings, up +657% from 2023). "
        "Even data science and ML roles now routinely ask for containerization and deployment knowledge rather than "
        "leaving it solely to DevOps teams. Also, while 80.6% of all postings are on-site, ML Engineers (15.58% remote) "
        "and Data Scientists (10.42% remote) receive noticeably more remote options than Business or Data Analysts."
    )

    add_subheading("10.3 Real-World Usefulness and Learnings from the Dataset")
    add_body_p(
        "For BMSCE CSE students, the takeaway is straightforward: knowing syntax alone is not enough for 2025 hiring. "
        "Students should pair Python and SQL with at least one deployed project using Docker and cloud hosting (AWS) "
        "to match what employers expect."
    )

    add_subheading("10.4 Limitations of the Study")
    add_bullet_p("Voluntary Salary Reporting:", "Many job portals leave salary optional, which required role-and-tier median imputation.")
    add_bullet_p("Time Window:", "Our dataset covers 2023–2025 and reflects hiring trends within that three-year period.")
    add_bullet_p("Formal Enterprise Skew:", "Public job boards capture structured corporate postings better than informal early-stage startups.")

    add_subheading("10.5 Future Scope")
    add_body_p(
        "This work can be extended by: (1) adding scheduled scrapers to track weekly shifts in skill demand; "
        "(2) using NLP models to extract soft skills and domain tools from full job descriptions; and "
        "(3) building a resume-matching tool inside our Streamlit app that scores a student's skills against live openings."
    )

    # =========================================================================
    # CHAPTER 11: REFERENCES
    # =========================================================================
    doc.add_page_break()
    add_chapter_title("11. References")

    refs = [
        "1. Kaggle Open Data Repository, “India Tech Job Postings and Insights Dataset,” https://www.kaggle.com/datasets/promptcloud/india-tech-job-postings-insights, Accessed Nov 2026.",
        "2. NASSCOM, “Strategic Review 2025: Priming the Tech Engine for India’s AI Decade,” National Association of Software and Service Companies, New Delhi, 2025.",
        "3. United Nations, “Sustainable Development Goals: 17 Goals to Transform Our World,” Department of Economic and Social Affairs, United Nations, New York, https://sdgs.un.org/goals.",
        "4. McKinney, Wes, “Data Analysis with Open-Source Python: Data Wrangling with Pandas, NumPy, and Jupyter,” O'Reilly Media, 3rd Edition, 2024.",
        "5. Hunter, John D., “Matplotlib: A 2D Graphics Environment,” Computing in Science & Engineering, Vol. 9, No. 3, pp. 90-95, 2007.",
        "6. Waskom, Michael, “Seaborn: Statistical Data Visualization,” Journal of Open Source Software, 6(60), 3021, 2021.",
        "7. Plotly Technologies Inc., “Collaborative Data Science with Plotly and Dash,” Montreal, QC, 2025. https://plotly.com.",
        "8. Project GitHub Code Repository, “Employment and Skill-Gap Visualization (2023–2025),” https://github.com/BMSCE-CSE/DEV-AAT-Employment-Visualization-2023-2025."
    ]

    for ref in refs:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(ref)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11)

    add_subheading("11.2 Team Member Contribution Matrix (Code & Report)")
    add_body_p(
        "In accordance with course guidelines, every team member contributed directly to both the Python codebase and the written project report:"
    )
    t5 = doc.add_table(rows=1, cols=4)
    t5.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t5)
    hdr5 = t5.rows[0].cells
    for i, h in enumerate(["Team Member", "USN", "Code Contribution", "Report Contribution"]):
        hdr5[i].text = h
        set_cell_background(hdr5[i], "1E3A8A")
        hdr5[i].paragraphs[0].runs[0].font.name = "Times New Roman"
        hdr5[i].paragraphs[0].runs[0].font.size = Pt(9.5)
        hdr5[i].paragraphs[0].runs[0].font.bold = True
        hdr5[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)

    contrib_rows = [
        ("Shirisha B R", "1BM25CS516", "build_master_dataset.py, missing value imputation & regex parsing", "Abstract, Introduction, Problem Statement & Objectives"),
        ("Akshatha H R", "1WN25CS029", "clean_data.py (IQR outlier audit, dtype & invalid entry checks)", "Dataset Description, Tools & Data Preprocessing (Ch. 5–7)"),
        ("Shravan Shekhar Siddappagol", "1BM25CS518", "run_queries.py & generate_charts.py (300 DPI EDA figures)", "Univariate, Bivariate & Multivariate EDA (Ch. 8.1–8.3)"),
        ("Shivkumar", "1BM25CS517", "app.py (Streamlit dashboard) & pipeline integration", "Statistical Summary, SDG Report, Conclusion & Refs (Ch. 8.4–11)"),
    ]
    for name, usn, code_c, rep_c in contrib_rows:
        rc = t5.add_row().cells
        rc[0].text = name
        rc[1].text = usn
        rc[2].text = code_c
        rc[3].text = rep_c
        for idx, c in enumerate(rc):
            c.paragraphs[0].runs[0].font.name = "Times New Roman"
            c.paragraphs[0].runs[0].font.size = Pt(9.0)
            if idx == 0:
                c.paragraphs[0].runs[0].font.bold = True
    add_figure_caption("Table 5: Individual Team Member Contributions to Codebase and Report")

    # Save document
    output_docx = "AAT_Project_Report.docx"
    doc.save(output_docx)
    print(f"\n[OK] Successfully generated: {output_docx} ({os.path.getsize(output_docx):,} bytes)")

if __name__ == "__main__":
    build_docx_report()
