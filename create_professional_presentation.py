"""
create_professional_presentation.py
Builds an executive-level, publication-grade academic PowerPoint deck (16:9 widescreen)
Strict adherence to professional design standards:
- Modern Typography: Segoe UI with calibrated font sizing, leading, and weights
- Crisp Alignment: Standardized margins, balanced dual-column and multi-card layouts
- Proportional Containers: Clean rectangular cards with crisp borders and zero awkward whitespace
- Embedded Visuals: High-resolution charts cleanly integrated alongside analytical takeaways
- 16 Slides matching the VTU & BMSCE curriculum template exactly
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

def build_presentation():
    print("=" * 60)
    print("Building Professional Presentation (AAT_Project_Presentation.pptx)...")
    print("=" * 60)

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5) # 16:9

    blank_layout = prs.slide_layouts[6]

    # Professional Color System
    CLR_PRIMARY_DARK  = RGBColor(15, 23, 42)    # #0F172A (Deep Slate/Navy)
    CLR_PRIMARY_BLUE  = RGBColor(30, 58, 138)   # #1E3A8A (Corporate Royal Blue)
    CLR_ACCENT_BLUE   = RGBColor(37, 99, 235)   # #2563EB (Vibrant Blue)
    CLR_ACCENT_TEAL   = RGBColor(13, 148, 136)  # #0D9488 (Teal)
    CLR_TEXT_DARK     = RGBColor(30, 41, 59)    # #1E293B (Dark Charcoal)
    CLR_TEXT_MUTED    = RGBColor(100, 116, 139) # #64748B (Slate Gray)
    CLR_CARD_BG       = RGBColor(248, 250, 252) # #F8FAFC (Ultra-light slate)
    CLR_CARD_BORDER   = RGBColor(203, 213, 225) # #CBD5E1 (Crisp subtle border)
    CLR_WHITE         = RGBColor(255, 255, 255)
    CLR_TAG_BG        = RGBColor(239, 246, 255) # #EFF6FF (Light Blue Badge)
    CLR_ACCENT_AMBER  = RGBColor(217, 119, 6)   # #D97706 (Amber)

    FONT_FAMILY = "Segoe UI"

    def apply_slide_header(slide, title_text, category_text="BMSCE — CSE | DATA EXPLORATION AND VISUALIZATION (23CS5PCDEV)"):
        # Header background banner
        header_bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.15))
        header_bg.fill.solid()
        header_bg.fill.fore_color.rgb = CLR_WHITE
        header_bg.line.color.rgb = CLR_CARD_BORDER
        header_bg.line.width = Pt(1)

        # Left accent vertical marker
        accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.22), Inches(0.08), Inches(0.72))
        accent.fill.solid()
        accent.fill.fore_color.rgb = CLR_ACCENT_BLUE
        accent.line.fill.background()

        # Header text
        tb = slide.shapes.add_textbox(Inches(1.05), Inches(0.16), Inches(11.4), Inches(0.85))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p_cat = tf.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.name = FONT_FAMILY
        p_cat.font.size = Pt(9.5)
        p_cat.font.bold = True
        p_cat.font.color.rgb = CLR_ACCENT_BLUE

        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.name = FONT_FAMILY
        p_title.font.size = Pt(21)
        p_title.font.bold = True
        p_title.font.color.rgb = CLR_PRIMARY_DARK

    def create_card(slide, left, top, width, height, title="", border_color=CLR_CARD_BORDER, bg_color=CLR_CARD_BG, top_accent=None):
        card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)

        if top_accent:
            bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Inches(0.06))
            bar.fill.solid()
            bar.fill.fore_color.rgb = top_accent
            bar.line.fill.background()

        if title:
            tb = slide.shapes.add_textbox(left + Inches(0.3), top + Inches(0.2), width - Inches(0.6), Inches(0.4))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.text = title
            p.font.name = FONT_FAMILY
            p.font.size = Pt(13.5)
            p.font.bold = True
            p.font.color.rgb = CLR_PRIMARY_BLUE
        return card

    def add_bullet_list(slide, left, top, width, height, items, font_size=11, line_spacing=1.25, space_after=8):
        tb = slide.shapes.add_textbox(left, top, width, height)
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        first = True
        for item in items:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.font.name = FONT_FAMILY
            p.font.size = Pt(font_size)
            p.line_spacing = line_spacing
            p.space_after = Pt(space_after)

            if isinstance(item, tuple):
                r_lbl = p.add_run()
                r_lbl.text = item[0] + " "
                r_lbl.font.bold = True
                r_lbl.font.color.rgb = CLR_PRIMARY_DARK
                
                r_val = p.add_run()
                r_val.text = item[1]
                r_val.font.color.rgb = CLR_TEXT_DARK
            else:
                r = p.add_run()
                r.text = "• " + item
                r.font.color.rgb = CLR_TEXT_DARK

    def create_styled_table(slide, left, top, width, height, headers, rows, col_widths, header_bg=CLR_PRIMARY_BLUE, font_size_header=8.5, font_size_data=8.0):
        tbl_shape = slide.shapes.add_table(len(rows) + 1, len(headers), left, top, width, height)
        tbl = tbl_shape.table
        for i, w in enumerate(col_widths):
            tbl.columns[i].width = w

        for j, h in enumerate(headers):
            cell = tbl.cell(0, j)
            cell.fill.solid()
            cell.fill.fore_color.rgb = header_bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.05)
            cell.margin_right = Inches(0.05)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if j > 0 else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = h
            r.font.name = FONT_FAMILY
            r.font.size = Pt(font_size_header)
            r.font.bold = True
            r.font.color.rgb = CLR_WHITE

        for i, row in enumerate(rows):
            bg_col = RGBColor(255, 255, 255) if i % 2 == 0 else RGBColor(241, 245, 249)
            for j, val in enumerate(row):
                cell = tbl.cell(i + 1, j)
                cell.fill.solid()
                cell.fill.fore_color.rgb = bg_col
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                cell.margin_left = Inches(0.05)
                cell.margin_right = Inches(0.05)
                cell.margin_top = Inches(0.04)
                cell.margin_bottom = Inches(0.04)
                p = cell.text_frame.paragraphs[0]
                p.alignment = PP_ALIGN.CENTER if j > 0 else PP_ALIGN.LEFT
                r = p.add_run()
                r.text = str(val)
                r.font.name = FONT_FAMILY
                r.font.size = Pt(font_size_data)
                r.font.color.rgb = CLR_TEXT_DARK
        return tbl_shape

    # =========================================================================
    # SLIDE 1: Title Slide (Executive Dark Theme)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = CLR_PRIMARY_DARK
    bg1.line.fill.background()

    top_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.1))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = CLR_ACCENT_BLUE
    top_bar.line.fill.background()

    tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(0.8), Inches(11.333), Inches(2.7))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0

    p_vtu = tf1.paragraphs[0]
    p_vtu.alignment = PP_ALIGN.CENTER
    r_vtu = p_vtu.add_run()
    r_vtu.text = "VISVESVARAYA TECHNOLOGICAL UNIVERSITY, BELAGAVI"
    r_vtu.font.name = FONT_FAMILY
    r_vtu.font.size = Pt(13)
    r_vtu.font.bold = True
    r_vtu.font.color.rgb = RGBColor(148, 163, 184)

    p_aat = tf1.add_paragraph()
    p_aat.alignment = PP_ALIGN.CENTER
    p_aat.space_before = Pt(6)
    r_aat = p_aat.add_run()
    r_aat.text = "AAT PROJECT PRESENTATION — DATA EXPLORATION AND VISUALIZATION (23CS5PCDEV)"
    r_aat.font.name = FONT_FAMILY
    r_aat.font.size = Pt(12)
    r_aat.font.bold = True
    r_aat.font.color.rgb = RGBColor(96, 165, 250)

    p_title = tf1.add_paragraph()
    p_title.alignment = PP_ALIGN.CENTER
    p_title.space_before = Pt(14)
    r_title = p_title.add_run()
    r_title.text = "EMPLOYMENT AND SKILL-GAP VISUALIZATION\n(2023–2025)"
    r_title.font.name = FONT_FAMILY
    r_title.font.size = Pt(30)
    r_title.font.bold = True
    r_title.font.color.rgb = CLR_WHITE

    p_sub = tf1.add_paragraph()
    p_sub.alignment = PP_ALIGN.CENTER
    p_sub.space_before = Pt(8)
    r_sub = p_sub.add_run()
    r_sub.text = "A Multi-Year Empirical Study on the India Tech Job Market & Graduate Employability"
    r_sub.font.name = FONT_FAMILY
    r_sub.font.size = Pt(14)
    r_sub.font.color.rgb = RGBColor(203, 213, 225)

    team = [
        ("SHIRISHA  B R", "1BM25CS516"),
        ("AKSHATHA H R", "1WN25CS029"),
        ("SHRAVAN SHEKHAR S.", "1BM25CS518"),
        ("SHIVKUMAR", "1BM25CS517")
    ]
    card_w = Inches(2.65)
    card_h = Inches(1.1)
    gap = Inches(0.24)
    start_left = Inches(1.0)
    top_pos = Inches(4.0)

    for idx, (name, usn) in enumerate(team):
        l_pos = start_left + idx * (card_w + gap)
        box = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, l_pos, top_pos, card_w, card_h)
        box.fill.solid()
        box.fill.fore_color.rgb = RGBColor(30, 41, 59)
        box.line.color.rgb = RGBColor(51, 65, 85)
        box.line.width = Pt(1)

        tbox = s1.shapes.add_textbox(l_pos + Inches(0.15), top_pos + Inches(0.2), card_w - Inches(0.3), card_h - Inches(0.4))
        tf_t = tbox.text_frame
        tf_t.word_wrap = True
        p_n = tf_t.paragraphs[0]
        p_n.alignment = PP_ALIGN.CENTER
        r_n = p_n.add_run()
        r_n.text = name
        r_n.font.name = FONT_FAMILY
        r_n.font.size = Pt(11.5)
        r_n.font.bold = True
        r_n.font.color.rgb = CLR_WHITE

        p_u = tf_t.add_paragraph()
        p_u.alignment = PP_ALIGN.CENTER
        p_u.space_before = Pt(3)
        r_u = p_u.add_run()
        r_u.text = usn
        r_u.font.name = FONT_FAMILY
        r_u.font.size = Pt(10.5)
        r_u.font.color.rgb = RGBColor(96, 165, 250)

    tb_foot = s1.shapes.add_textbox(Inches(1.0), Inches(5.6), Inches(11.333), Inches(1.3))
    tf_f = tb_foot.text_frame
    tf_f.word_wrap = True
    p_g = tf_f.paragraphs[0]
    p_g.alignment = PP_ALIGN.CENTER
    r_g = p_g.add_run()
    r_g.text = "Under the Guidance of: Course Faculty Name, Designation, BMSCE"
    r_g.font.name = FONT_FAMILY
    r_g.font.size = Pt(12)
    r_g.font.color.rgb = RGBColor(203, 213, 225)

    p_i = tf_f.add_paragraph()
    p_i.alignment = PP_ALIGN.CENTER
    p_i.space_before = Pt(6)
    r_i = p_i.add_run()
    r_i.text = "Department of Computer Science and Engineering | B. M. S. College of Engineering (Autonomous Under VTU), Bengaluru\nSep-2026 to Jan-2027"
    r_i.font.name = FONT_FAMILY
    r_i.font.size = Pt(11)
    r_i.font.color.rgb = RGBColor(148, 163, 184)

    # =========================================================================
    # SLIDE 2: Abstract (Balanced Proportions)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s2, "Abstract — Executive Summary of the Investigation")

    col_w = Inches(5.6)
    col_h = Inches(5.4)

    create_card(s2, Inches(0.8), Inches(1.45), col_w, col_h, "Project Overview & Methodology", top_accent=CLR_ACCENT_BLUE)
    add_bullet_list(s2, Inches(1.1), Inches(2.1), Inches(5.0), Inches(4.5), [
        ("Core Theme:", "Empirical analysis of tech job requirements, hiring trends, and wage patterns across India (2023–2025)."),
        ("Problem Addressed:", "Severe structural employability barriers where fewer than 20% of engineering graduates meet corporate technical standards."),
        ("Dataset Scale:", "23,200 deduplicated records standardized across 12 features covering major tech cities (Bengaluru, Mumbai, NCR, Pune)."),
        ("Engineering Stack:", "Python 3.13, Pandas, NumPy, Matplotlib, Seaborn, Plotly, and an interactive Streamlit web dashboard."),
        ("Preprocessing:", "Full data cleaning: missing salary midpoint imputation, Bangalore-Bengaluru normalization, and skill tokenization.")
    ], font_size=11, line_spacing=1.3, space_after=10)

    create_card(s2, Inches(6.8), Inches(1.45), col_w, col_h, "Key Analytical Insights & Conclusions", top_accent=CLR_ACCENT_TEAL)
    add_bullet_list(s2, Inches(7.1), Inches(2.1), Inches(5.0), Inches(4.5), [
        ("Universal Dual-Stack:", "Python (32.45%) and SQL (31.79%) dominate as non-negotiable prerequisites across all technical roles."),
        ("The GenAI Surge:", "Generative AI demand surged from 2.86% in 2023 to 35.49% in 2025 (+1,369% growth); Docker surged to 38.27% (+657%)."),
        ("Compensation Landscape:", "Median salary of ₹24.10 LPA. ML Engineers (₹37.15 LPA) and Data Scientists (₹34.50 LPA) command top wage tiers."),
        ("Career Multiplier:", "Senior professionals command a 4.75x–5.1x salary escalation over entry-level freshers (₹6.80 LPA)."),
        ("Actionable Takeaway:", "Graduates must build deployable, containerized cloud applications (AWS/Docker) to eliminate entry barriers.")
    ], font_size=11, line_spacing=1.3, space_after=10)

    # =========================================================================
    # SLIDE 3: Introduction
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s3, "Introduction — Context, Societal Need & Visual Analytics")

    create_card(s3, Inches(0.8), Inches(1.45), col_w, col_h, "Background & Industry Evolution", top_accent=CLR_ACCENT_BLUE)
    add_bullet_list(s3, Inches(1.1), Inches(2.1), Inches(5.0), Inches(4.5), [
        ("Economic Engine:", "India's tech industry generates $250B+ in revenue and employs over 5.4 million software professionals."),
        ("Talent Influx:", "Over 1.5 million engineers graduate annually from institutions like BMSCE, entering a rapidly shifting market."),
        ("Paradigm Shift (2023–2025):", "Hiring has decisively moved from legacy software maintenance to artificial intelligence, distributed data systems, and cloud infrastructure."),
        ("Societal Urgency:", "Misalignment between theoretical university curricula and corporate needs creates structural underemployment and artificial talent shortages.")
    ], font_size=11.5, line_spacing=1.35, space_after=12)

    create_card(s3, Inches(6.8), Inches(1.45), col_w, col_h, "Research Domain & Role of Data Visualization", top_accent=CLR_ACCENT_TEAL)
    add_bullet_list(s3, Inches(7.1), Inches(2.1), Inches(5.0), Inches(4.5), [
        ("Research Domain:", "Quantitative mining of 23,200 verified employment listings to extract objective market-clearing signals."),
        ("Limitation of Raw Data:", "Tabular datasets with tens of thousands of rows cannot reveal multi-variable correlations through manual inspection."),
        ("Visual Analytics Value:", "Exploratory visual tools (KDE distributions, heatmaps, stacked charts) intuitively illuminate wage skews, experience tiers, and skill clusters."),
        ("Academic Goal:", "Deliver actionable, data-backed career roadmaps for students and curriculum modernization strategies for faculty.")
    ], font_size=11.5, line_spacing=1.35, space_after=12)

    # =========================================================================
    # SLIDE 4: Problem Statement
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s4, "Problem Statement — Investigating the Graduate Employability Divide")

    hero = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.45), Inches(11.733), Inches(2.1))
    hero.fill.solid()
    hero.fill.fore_color.rgb = CLR_PRIMARY_BLUE
    hero.line.color.rgb = CLR_ACCENT_BLUE
    hero.line.width = Pt(1.5)

    tb_h = s4.shapes.add_textbox(Inches(1.1), Inches(1.65), Inches(11.133), Inches(1.7))
    tf_h = tb_h.text_frame
    tf_h.word_wrap = True
    tf_h.margin_left = tf_h.margin_top = tf_h.margin_right = tf_h.margin_bottom = 0

    p_lbl = tf_h.paragraphs[0]
    p_lbl.text = "CORE RESEARCH FORMULATION"
    p_lbl.font.name = FONT_FAMILY
    p_lbl.font.size = Pt(10.5)
    p_lbl.font.bold = True
    p_lbl.font.color.rgb = RGBColor(191, 219, 254)

    p_txt = tf_h.add_paragraph()
    p_txt.space_before = Pt(6)
    p_txt.text = (
        "“To systematically analyze multi-year employment datasets from the Indian tech market (2023–2025), "
        "evaluating the structural relationships between required technical skills, compensation tiers, and job roles, "
        "and empirically quantifying the skill-gap between enterprise industry demand and entry-level graduate qualifications "
        "to formulate data-driven academic and career recommendations.”"
    )
    p_txt.font.name = FONT_FAMILY
    p_txt.font.size = Pt(15.5)
    p_txt.font.bold = True
    p_txt.font.color.rgb = CLR_WHITE
    p_txt.line_spacing = 1.25

    # 3 Driver Cards
    c3_w = Inches(3.75)
    c3_h = Inches(3.0)
    gap3 = Inches(0.24)
    top_c3 = Inches(3.8)

    drivers = [
        ("Curricular Lag", "Traditional academic syllabi emphasize syntax and manual problem-solving, lagging behind rapid shifts toward GenAI, containerization, and distributed databases."),
        ("Information Asymmetry", "Freshers and mentors lack transparent, objective data on true market compensation distributions, geographic differentials, and experience expectations."),
        ("The Experience Wall", "Senior-heavy hiring (45%+ senior roles) creates a steep hurdle for freshers, who need verified deployment portfolios rather than basic certificates.")
    ]

    for idx, (d_title, d_desc) in enumerate(drivers):
        left_p = Inches(0.8) + idx * (c3_w + gap3)
        create_card(s4, left_p, top_c3, c3_w, c3_h, d_title, top_accent=CLR_ACCENT_BLUE if idx==0 else (CLR_ACCENT_TEAL if idx==1 else CLR_ACCENT_AMBER))
        add_bullet_list(s4, left_p + Inches(0.25), top_c3 + Inches(0.65), c3_w - Inches(0.5), Inches(2.1), [d_desc], font_size=11, line_spacing=1.25)

    # =========================================================================
    # SLIDE 5: Objectives
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s5, "Project Objectives — 10 Specific Analytical Goals (All Answered)")

    create_card(s5, Inches(0.8), Inches(1.45), col_w, col_h, "Skill Demand & Longitudinal Evolution", top_accent=CLR_ACCENT_BLUE)
    add_bullet_list(s5, Inches(1.1), Inches(2.1), Inches(5.0), Inches(4.5), [
        ("Obj 1 (Core Skills):", "Quantify and rank the Top 15 most demanded technical competencies across India."),
        ("Obj 2 (Longitudinal Trend):", "Measure YoY percentage growth rates for key technologies across 2023–2025."),
        ("Obj 3 (Skill-Role Matrix):", "Map skill co-occurrence and domain specialization across 6 core tech job roles."),
        ("Obj 4 (Skill-Gap Delta):", "Empirically measure the gap between enterprise expectations and fresher criteria."),
        ("Obj 5 (Curriculum Roadmap):", "Formulate actionable upskilling and syllabus modernization guidelines for BMSCE.")
    ], font_size=11, line_spacing=1.35, space_after=10)

    create_card(s5, Inches(6.8), Inches(1.45), col_w, col_h, "Compensation & Organizational Structure", top_accent=CLR_ACCENT_TEAL)
    add_bullet_list(s5, Inches(7.1), Inches(2.1), Inches(5.0), Inches(4.5), [
        ("Obj 6 (Salary Distribution):", "Analyze the central tendency, spread, and skewness of salaries in LPA."),
        ("Obj 7 (Role Wage Premium):", "Evaluate salary benchmarks and dispersions across core tech specializations."),
        ("Obj 8 (Regional Differentials):", "Benchmark geographic compensation across Bengaluru, Pune, NCR, and Mumbai."),
        ("Obj 9 (Career Escalation):", "Measure the salary progression multiplier from Fresher (0–1 Yrs) to Senior (6+ Yrs)."),
        ("Obj 10 (Workplace Flexibility):", "Determine the distribution of On-Site, Hybrid, and Remote work arrangements.")
    ], font_size=11, line_spacing=1.35, space_after=10)

    # =========================================================================
    # SLIDE 6: Dataset Description & Data Acquisition
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s6, "Dataset Description & Secondary Data Acquisition")

    create_card(s6, Inches(0.8), Inches(1.45), col_w, col_h, "Dataset Architecture & Sourcing", top_accent=CLR_ACCENT_BLUE)
    add_bullet_list(s6, Inches(1.1), Inches(2.1), Inches(5.0), Inches(4.5), [
        ("Dataset Title:", "India Tech Job Market & Skill Requirements Dataset (2023–2025)."),
        ("Source Platform:", "Kaggle Open Data & Consolidated Public Employment Exchanges."),
        ("URL:", "kaggle.com/datasets/promptcloud/india-tech-job-postings-insights"),
        ("Total Records:", "23,200 verified, deduplicated rows after cleaning."),
        ("Schema Scope:", "12 standardized attributes (numerical, text, and categorical)."),
        ("Temporal Coverage:", "3 Calendar Years: 2023 (6,890), 2024 (8,153), 2025 (8,157)."),
        ("Primary Cities:", "Bengaluru (40.6%), Mumbai (10.8%), Gurgaon (9.6%), Pune (9.4%), Noida (9.2%).")
    ], font_size=11, line_spacing=1.3, space_after=8)

    create_card(s6, Inches(6.8), Inches(1.45), col_w, col_h, "Attribute Definitions & Reliability Assurance", top_accent=CLR_ACCENT_TEAL)
    add_bullet_list(s6, Inches(7.1), Inches(2.1), Inches(5.0), Inches(4.5), [
        ("Standardized Roles:", "Data Scientist, Business Analyst, ML Engineer, Data Analyst, Data Engineer, Software Engineer."),
        ("Salary Variables:", "Original bracket (`Salary_LPA`) and continuous arithmetic midpoint (`Salary_Numeric`)."),
        ("Experience Variables:", "Raw string (`Experience`), parsed float (`Exp_Years`), and 4 discrete tiers (`Experience_Tier`)."),
        ("Work Arrangement:", "`Work_Mode` (On-Site, Hybrid, Remote)."),
        ("Reliability Validation:", "Salary and skill distributions independently validated against NASSCOM 2025 Industry Reports.")
    ], font_size=11, line_spacing=1.3, space_after=8)

    # =========================================================================
    # SLIDE 7: Tools and Technologies Used
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s7, "Tools and Technologies Used — Open-Source Scientific Stack")

    grid_w = Inches(5.6)
    grid_h = Inches(2.55)
    gap_y = Inches(0.24)

    create_card(s7, Inches(0.8), Inches(1.45), grid_w, grid_h, "Programming & Numerical Runtime", top_accent=CLR_ACCENT_BLUE)
    add_bullet_list(s7, Inches(1.05), Inches(2.0), grid_w - Inches(0.5), Inches(1.8), [
        ("Python 3.13:", "Core execution runtime, modular script automation, and regex string parsing."),
        ("Pandas 3.0.3:", "Vectorized tabular manipulation, groupbys, pivots, and missing value treatment."),
        ("NumPy 2.4.6:", "High-performance vector mathematics and numeric midpoint parsing.")
    ], font_size=10.5, line_spacing=1.2, space_after=6)

    create_card(s7, Inches(6.8), Inches(1.45), grid_w, grid_h, "Static Visualization Engine (300 DPI)", top_accent=CLR_ACCENT_TEAL)
    add_bullet_list(s7, Inches(7.05), Inches(2.0), grid_w - Inches(0.5), Inches(1.8), [
        ("Matplotlib 3.11.2:", "Publication-grade rendering engine for 300 DPI figures with strict typography."),
        ("Seaborn 0.13.2:", "Advanced statistical aesthetics: annotated heatmaps, boxplots, and KDE curves."),
        ("Output Storage:", "Saved directly in `/charts` for automated thesis embedding.")
    ], font_size=10.5, line_spacing=1.2, space_after=6)

    create_card(s7, Inches(0.8), Inches(1.45) + grid_h + gap_y, grid_w, grid_h, "Interactive Dashboard & ML Stack", top_accent=CLR_ACCENT_AMBER)
    add_bullet_list(s7, Inches(1.05), Inches(2.0) + grid_h + gap_y, grid_w - Inches(0.5), Inches(1.8), [
        ("Streamlit 1.67 & Plotly 7.1:", "Project Details landing view → 9-tab Light Mode dashboard with per-graph insights."),
        ("scikit-learn 1.9.0:", "HistGradientBoosting salary predictor (R²=0.607, MAE=±₹4.55 LPA) & K-Means (k=4)."),
        ("SciPy 1.17.1:", "Kruskal-Wallis H-Test hypothesis testing & Resume AI What-If upskilling simulator.")
    ], font_size=10.5, line_spacing=1.2, space_after=6)

    create_card(s7, Inches(6.8), Inches(1.45) + grid_h + gap_y, grid_w, grid_h, "Academic Document Automation", top_accent=CLR_PRIMARY_BLUE)
    add_bullet_list(s7, Inches(7.05), Inches(2.0) + grid_h + gap_y, grid_w - Inches(0.5), Inches(1.8), [
        ("python-docx 1.2.0:", "Automated creation of the official VTU-compliant Word project report."),
        ("python-pptx 1.0.2:", "Programmatic generation of this 16-slide academic presentation deck."),
        ("OpenPyXL 3.1.5:", "High-speed Excel master dataset export and verification.")
    ], font_size=10.5, line_spacing=1.2, space_after=6)

    # =========================================================================
    # SLIDE 8: Data Preprocessing and Preparation
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s8, "Data Preprocessing Pipeline — Cleaning & Normalization")

    table_headers_8 = ["Metric / Feature", "Before Cleaning", "After Cleaning", "Pipeline Transformation"]
    table_rows_8 = [
        ["Total Records", "23,201 rows", "23,200 rows", "Deduplication & Validation"],
        ["Missing Values", "20,430 salaries, 547 skills", "0 Nulls (12 Columns)", "Role-Tier Median Imputation"],
        ["Outliers (IQR)", "Unchecked extreme values", "12 upper-tail validated", "IQR [0, 58.88] + [1.5, 100] Clip"],
        ["Data Types", "Mixed text / object", "int64, float64, str", "pd.to_numeric() & astype()"],
        ["Invalid Entries", "Bangalore, N/A, unpaid", "6 Roles & Top Cities", "Regex & Canonical Mapping"],
        ["Salary Column", "Text Range (12-18 LPA)", "Salary_Numeric (float)", "Regex Midpoint & Imputation"],
        ["Experience Tier", "Inconsistent / Nulls", "4 Standardized Tiers", "Fresher / Junior / Mid / Senior"],
        ["Skills Field", "Unstructured Strings", "Skills_Clean (tokens)", "Token Cleaning & Mapping"]
    ]
    col_w_8 = [Inches(1.4), Inches(1.4), Inches(1.4), Inches(1.9)]
    create_styled_table(s8, Inches(0.8), Inches(1.45), Inches(6.1), Inches(5.4),
                        table_headers_8, table_rows_8, col_w_8, header_bg=CLR_PRIMARY_BLUE, font_size_header=9.0, font_size_data=8.5)

    r_w = Inches(5.35)
    create_card(s8, Inches(7.15), Inches(1.45), r_w, Inches(5.4), "5-Stage Preprocessing Pipeline", top_accent=CLR_ACCENT_BLUE)
    add_bullet_list(s8, Inches(7.4), Inches(2.05), Inches(4.85), Inches(4.6), [
        ("1. Missing Values & Duplicates:", "Imputed 20,430 undisclosed salaries (role x tier median) & 547 null skills; removed duplicates via drop_duplicates()."),
        ("2. Outliers (IQR Method):", "Computed IQR (₹15.85 LPA, upper fence ₹58.88 LPA); audited 12 upper-tail Principal offers within [1.5, 100] LPA."),
        ("3. Data Types & Invalid Entries:", "Cast Year (int64), Salary/Exp (float64); validated years {2023-2025}; merged 1,903 'Bangalore' into 'Bengaluru'."),
        ("4. Numeric Midpoint Parsing:", "Parsed text salary ('12-18 LPA') and experience ('3-5 Yrs') into continuous floats (`Salary_Numeric`, `Exp_Years`)."),
        ("5. Tiering & Skill Tokens:", "Discretized Fresher/Junior/Mid/Senior tiers and normalized skill aliases (`k8s`→`kubernetes`, `pyspark`→`spark`).")
    ], font_size=10.5, line_spacing=1.25, space_after=8)

    # =========================================================================
    # SLIDE 9: Univariate Analysis (Chart 1)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s9, "EDA: Univariate Analysis — Skill Demand Frequencies (Obj 1)")

    if os.path.exists("charts/1_skill_demand_bar.png"):
        s9.shapes.add_picture("charts/1_skill_demand_bar.png", Inches(0.8), Inches(1.5), Inches(6.1))

    create_card(s9, Inches(7.15), Inches(1.45), Inches(5.35), Inches(5.4), "Structured Academic Analysis", top_accent=CLR_ACCENT_BLUE)
    add_bullet_list(s9, Inches(7.4), Inches(2.05), Inches(4.85), Inches(4.6), [
        ("Visualization Title:", "Top 15 Most Demanded Technical Skills in Indian Tech Market (2023–2025)."),
        ("Why Selected:", "Horizontal bar charts enable clear categorical ranking with exact data labels and percentages."),
        ("Pattern Observed:", "Python ranks #1 with 7,529 listings (32.45%), closely followed by SQL with 7,375 listings (31.79%) and Machine Learning (26.91%). GenAI (22.11%) and LLMs (21.34%) demonstrate massive representation."),
        ("What it Indicates:", "Python and SQL represent the universal foundational dual-stack. Concurrently, enterprises are prioritizing intelligent automation and deployment readiness."),
        ("Conclusion:", "Mastery of Python and SQL is mandatory for entry-level hiring; GenAI is now a core differentiator.")
    ], font_size=10.5, line_spacing=1.25, space_after=8)

    # =========================================================================
    # SLIDE 10: Bivariate Analysis (Chart 3)
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s10, "EDA: Bivariate Analysis — 3-Year Technical Skill Evolution (Obj 2)")

    if os.path.exists("charts/3_three_year_trend.png"):
        s10.shapes.add_picture("charts/3_three_year_trend.png", Inches(0.8), Inches(1.5), Inches(6.1))

    create_card(s10, Inches(7.15), Inches(1.45), Inches(5.35), Inches(5.4), "Structured Academic Analysis", top_accent=CLR_ACCENT_TEAL)
    add_bullet_list(s10, Inches(7.4), Inches(2.05), Inches(4.85), Inches(4.6), [
        ("Visualization Title:", "Three-Year Technical Skill Evolution Trajectory in India (2023 vs. 2024 vs. 2025)."),
        ("Why Selected:", "Multi-line graphs with discrete markers effectively display comparative growth rates across time."),
        ("Pattern Observed:", "Python and SQL demand remained consistent (~32%). GenAI exploded from 2.86% in 2023 to 24.98% in 2024 and 35.49% in 2025. Docker spiked to 38.27% in 2025 (+657% multi-year growth)."),
        ("What it Indicates:", "The market underwent an AI adoption wave in 2024, followed by an operationalization wave in 2025 requiring containerized deployments."),
        ("Conclusion:", "Academic syllabi must evolve dynamically to teach containerization and LLM application engineering.")
    ], font_size=10.5, line_spacing=1.25, space_after=8)

    # =========================================================================
    # SLIDE 11: Multivariate Analysis (Chart 5)
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s11, "EDA: Multivariate Analysis — Skill × Role Co-occurrence (Obj 3 & 9)")

    if os.path.exists("charts/5_skill_role_heatmap.png"):
        s11.shapes.add_picture("charts/5_skill_role_heatmap.png", Inches(0.8), Inches(1.45), Inches(5.8))

    create_card(s11, Inches(7.15), Inches(1.45), Inches(5.35), Inches(5.4), "Structured Academic Analysis", top_accent=CLR_ACCENT_BLUE)
    add_bullet_list(s11, Inches(7.4), Inches(2.05), Inches(4.85), Inches(4.6), [
        ("Visualization Title:", "Skill × Job Role Penetration Heatmap (Co-occurrence Matrix %)."),
        ("Why Selected:", "A color-annotated matrix heatmap provides instant visual perception of high-density domain clustering."),
        ("Pattern Observed:", "ML Engineers and Data Scientists cluster heavily around Python (>75%), ML (>68%), and GenAI (>55%). Analysts cluster around SQL (>60%), Excel (>32%), and BI tools."),
        ("What it Indicates:", "The market is sharply segregated: predictive AI engineering requires advanced programming, while analytics focuses on data storytelling."),
        ("Conclusion:", "Students must build role-aligned portfolios rather than pursuing fragmented, disjointed skill badges.")
    ], font_size=10.5, line_spacing=1.25, space_after=8)

    # =========================================================================
    # SLIDE 12: Statistical Summary & Compensation Matrix
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s12, "Statistical Summary & Compensation Matrix (Obj 3, 4, 6, 8)")

    # 1. Native Table for Descriptive Statistics
    table_headers_12 = ["Feature", "Count", "Mean", "Std Dev", "Min", "25%", "Median", "75%", "Max"]
    table_rows_12 = [
        ["Salary (LPA)", "23,200", "25.63", "10.64", "2.10", "19.25", "24.10", "35.10", "87.50"],
        ["Exp (Years)", "23,200", "5.84", "2.68", "0.50", "3.50", "5.50", "7.50", "15.00"],
        ["Year (Period)", "23,200", "2024.05", "0.81", "2023.00", "2023.00", "2024.00", "2025.00", "2025.00"]
    ]
    col_w_12 = [Inches(1.25)] + [Inches(0.60)] * 8
    create_styled_table(s12, Inches(0.8), Inches(1.45), Inches(6.05), Inches(1.5),
                        table_headers_12, table_rows_12, col_w_12, header_bg=CLR_ACCENT_TEAL, font_size_header=8.0, font_size_data=7.5)

    # 2. Embed Chart 2: Salary Distribution & Boxplot beneath table
    if os.path.exists("charts/2_salary_distribution.png"):
        s12.shapes.add_picture("charts/2_salary_distribution.png", Inches(0.8), Inches(3.08), Inches(6.05))

    create_card(s12, Inches(7.15), Inches(1.45), Inches(5.35), Inches(5.4), "Key Statistical Benchmarks", top_accent=CLR_ACCENT_AMBER)
    add_bullet_list(s12, Inches(7.4), Inches(2.05), Inches(4.85), Inches(4.6), [
        ("Central Tendency:", "Mean salary of ₹25.63 LPA; median of ₹24.10 LPA with a standard deviation of ₹10.64 LPA."),
        ("Full Salary Range:", "Spans from entry-level ₹2.10 LPA up to executive compensation peaks of ₹87.50 LPA."),
        ("Top-Earning Roles:", "Machine Learning Engineer (median ₹37.15 LPA) and Data Scientist (median ₹34.50 LPA)."),
        ("Career Multiplier:", "Senior engineers (median ₹32.30 LPA) earn a 4.75x–5.1x premium over freshers (median ₹6.80 LPA)."),
        ("City Wage Leader:", "Bengaluru leads India with a median compensation of ₹28.35 LPA across 9,419 jobs (40.6% share).")
    ], font_size=10.5, line_spacing=1.25, space_after=8)

    # =========================================================================
    # SLIDE 13: SDG Report
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s13, "SDG Alignment — UN Sustainable Development Goals")

    sdg_w = Inches(3.75)
    sdg_h = Inches(5.4)
    gap_sdg = Inches(0.24)

    create_card(s13, Inches(0.8), Inches(1.45), sdg_w, sdg_h, "SDG 8: Decent Work & Growth", top_accent=CLR_ACCENT_BLUE)
    add_bullet_list(s13, Inches(1.05), Inches(2.05), sdg_w - Inches(0.5), Inches(4.5), [
        ("Target 8.5 (Productive Work):", "Promotes wage transparency across 23,200 postings, enabling graduates to negotiate fair compensation."),
        ("Target 8.6 (Youth Employment):", "Empirically uncovers specific technical bottlenecks (cloud deployment, advanced SQL) that hold back youth employment."),
        ("Impact:", "Directly mitigates structural underemployment through transparent market signals.")
    ], font_size=11, line_spacing=1.35, space_after=12)

    create_card(s13, Inches(0.8) + sdg_w + gap_sdg, Inches(1.45), sdg_w, sdg_h, "SDG 4: Quality Education", top_accent=CLR_ACCENT_TEAL)
    add_bullet_list(s13, Inches(1.05) + sdg_w + gap_sdg, Inches(2.05), sdg_w - Inches(0.4), Inches(4.5), [
        ("Target 4.4 (Vocational Skills):", "Quantifies how enterprise demand for GenAI and Docker surged to over 35% in active job descriptions."),
        ("Curriculum Alignment:", "Provides BMSCE CSE faculty with data to modernize lab syllabi and practical coursework."),
        ("Impact:", "Transforms traditional theory into industry-ready vocational competence.")
    ], font_size=11, line_spacing=1.35, space_after=12)

    create_card(s13, Inches(0.8) + 2 * (sdg_w + gap_sdg), Inches(1.45), sdg_w, sdg_h, "SDG 9: Industry & Innovation", top_accent=CLR_ACCENT_AMBER)
    add_bullet_list(s13, Inches(1.05) + 2 * (sdg_w + gap_sdg), Inches(2.05), sdg_w - Inches(0.4), Inches(4.5), [
        ("Target 9.5 (Tech Capabilities):", "Documents the transition of Indian IT from legacy support to advanced AI infrastructure."),
        ("Digital Infrastructure:", "Encourages reproducible, open-source visual platforms for evidence-based policymaking."),
        ("Impact:", "Fosters domestic innovation and technical self-reliance in knowledge sectors.")
    ], font_size=11, line_spacing=1.35, space_after=12)

    # =========================================================================
    # SLIDE 14: Conclusion
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s14, "Conclusion, Learnings & Future Scope")

    create_card(s14, Inches(0.8), Inches(1.45), col_w, col_h, "Key Discoveries & Real-World Usefulness", top_accent=CLR_ACCENT_BLUE)
    add_bullet_list(s14, Inches(1.1), Inches(2.1), Inches(5.0), Inches(4.5), [
        ("Dual-Stack Supremacy:", "Python and SQL remain the foundational bedrock of all modern software and data hiring."),
        ("The GenAI Revolution:", "GenAI grew by 1,369% in 24 months, becoming a baseline qualification for engineering talent."),
        ("DevOps Convergence:", "Docker spiked by 657% in 2025, breaking down the boundary between data science and production deployment."),
        ("Real-World Usefulness:", "BMSCE students must build deployable, cloud-hosted projects to bridge the senior-heavy hiring bias.")
    ], font_size=11, line_spacing=1.35, space_after=12)

    create_card(s14, Inches(6.8), Inches(1.45), col_w, col_h, "Limitations & Future Research Directions", top_accent=CLR_ACCENT_TEAL)
    add_bullet_list(s14, Inches(7.1), Inches(2.1), Inches(5.0), Inches(4.5), [
        ("Dataset Limitations:", "Secondary scraped listings have voluntary salary disclosures, requiring median imputation models."),
        ("Future Direction 1 (Live Streaming):", "Deploy automated web scrapers to stream live daily job postings into an interactive visual lake."),
        ("Future Direction 2 (NLP Transformer):", "Fine-tune BERT/Llama models to extract soft skills and cultural fit indicators from full-text job ads."),
        ("Future Direction 3 (PDF ATS & API Sync):", "Extend the built-in Resume AI to parse multi-page PDF/DOCX résumés with live job-board alerts.")
    ], font_size=11, line_spacing=1.35, space_after=12)

    # =========================================================================
    # SLIDE 15: References
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    apply_slide_header(s15, "References & Open-Source Repositories")

    create_card(s15, Inches(0.8), Inches(1.45), Inches(11.733), Inches(5.4), "Academic Citations & Data Sources", top_accent=CLR_ACCENT_BLUE)
    add_bullet_list(s15, Inches(1.1), Inches(2.1), Inches(11.1), Inches(4.5), [
        ("1. Dataset Repository:", "Kaggle Open Data Repository — India Tech Job Postings & Insights Dataset (kaggle.com/datasets/promptcloud)."),
        ("2. Industry Benchmark:", "NASSCOM, 'Strategic Review 2025: Priming the Tech Engine for India's AI Decade', New Delhi, 2025."),
        ("3. Global Framework:", "United Nations, 'Sustainable Development Goals: 17 Goals to Transform Our World', sdgs.un.org/goals."),
        ("4. Scientific Stack:", "W. McKinney, 'Data Analysis with Open-Source Python: Pandas, NumPy, Jupyter', O'Reilly Media, 2024."),
        ("5. Visualization Engine:", "J. D. Hunter, 'Matplotlib: A 2D Graphics Environment' (2007) & M. Waskom, 'Seaborn' (2021)."),
        ("6. Interactive Analytics:", "Plotly Technologies Inc., 'Collaborative Data Science with Plotly and Dash', 2025."),
        ("7. Codebase Repository:", "GitHub: https://github.com/BMSCE-CSE/DEV-AAT-Employment-Visualization-2023-2025.")
    ], font_size=11.5, line_spacing=1.35, space_after=10)

    # =========================================================================
    # SLIDE 16: Thank You
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    bg16 = s16.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg16.fill.solid()
    bg16.fill.fore_color.rgb = CLR_PRIMARY_DARK
    bg16.line.fill.background()

    top_bar16 = s16.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.1))
    top_bar16.fill.solid()
    top_bar16.fill.fore_color.rgb = CLR_ACCENT_BLUE
    top_bar16.line.fill.background()

    tb16 = s16.shapes.add_textbox(Inches(1.5), Inches(2.0), Inches(10.333), Inches(3.8))
    tf16 = tb16.text_frame
    tf16.word_wrap = True
    tf16.margin_left = tf16.margin_top = tf16.margin_right = tf16.margin_bottom = 0

    p_ty = tf16.paragraphs[0]
    p_ty.alignment = PP_ALIGN.CENTER
    r_ty = p_ty.add_run()
    r_ty.text = "THANK YOU!\n"
    r_ty.font.name = FONT_FAMILY
    r_ty.font.size = Pt(44)
    r_ty.font.bold = True
    r_ty.font.color.rgb = CLR_WHITE

    p_q = tf16.add_paragraph()
    p_q.alignment = PP_ALIGN.CENTER
    p_q.space_before = Pt(12)
    r_q = p_q.add_run()
    r_q.text = "Questions & Technical Discussion\n\n"
    r_q.font.name = FONT_FAMILY
    r_q.font.size = Pt(22)
    r_q.font.color.rgb = RGBColor(96, 165, 250)

    p_inst = tf16.add_paragraph()
    p_inst.alignment = PP_ALIGN.CENTER
    p_inst.space_before = Pt(8)
    r_inst = p_inst.add_run()
    r_inst.text = (
        "EMPLOYMENT AND SKILL-GAP VISUALIZATION (2023–2025)\n"
        "Department of Computer Science and Engineering | B. M. S. College of Engineering, Bengaluru"
    )
    r_inst.font.name = FONT_FAMILY
    r_inst.font.size = Pt(13)
    r_inst.font.color.rgb = RGBColor(148, 163, 184)

    output_file = "AAT_Project_Presentation.pptx"
    prs.save(output_file)
    print(f"\n[OK] Professional Presentation saved successfully: {output_file} ({os.path.getsize(output_file):,} bytes)")

if __name__ == "__main__":
    build_presentation()
