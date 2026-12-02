import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os
import win32com.client

def set_cell_background(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_script_document():
    doc = docx.Document()

    # Set page margins (0.75 in)
    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    CLR_NAVY = RGBColor(30, 58, 138)
    CLR_BLUE = RGBColor(37, 99, 235)
    CLR_DARK = RGBColor(15, 23, 42)
    CLR_SLATE = RGBColor(71, 85, 105)
    CLR_SPEECH = RGBColor(30, 41, 59)

    # Title
    p_t = doc.add_paragraph()
    p_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t.paragraph_format.space_after = Pt(4)
    r_t = p_t.add_run("Presentation Speaking Script (4 Team Members)")
    r_t.font.name = "Arial"
    r_t.font.size = Pt(20)
    r_t.font.bold = True
    r_t.font.color.rgb = CLR_NAVY

    # Subtitle
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run(
        "Employment and Skill-Gap Visualization (2023–2025) — India Tech Job Market\n"
        "B.M.S. College of Engineering, Bengaluru | Course: 23CS5PCDEV | Time: ~10 to 12 Minutes"
    )
    r_sub.font.name = "Arial"
    r_sub.font.size = Pt(10.5)
    r_sub.font.color.rgb = CLR_SLATE

    # Roster Table
    p_rt = doc.add_paragraph()
    p_rt.paragraph_format.space_before = Pt(6)
    p_rt.paragraph_format.space_after = Pt(4)
    r_rt = p_rt.add_run("Team Slide Allocation & Speaking Order")
    r_rt.font.name = "Arial"
    r_rt.font.size = Pt(12)
    r_rt.font.bold = True
    r_rt.font.color.rgb = CLR_NAVY

    table_data = [
        ["Speaker", "Name & USN", "Slides", "Key Topics Covered"],
        ["Speaker 1", "Shirisha B R (1BM25CS516)", "Slides 1 – 4", "Title, Abstract, Introduction, Problem Statement"],
        ["Speaker 2", "Akshatha H R (1WN25CS029)", "Slides 5 – 8", "10 Objectives, Kaggle Dataset, Python Stack, 5-Stage Cleaning"],
        ["Speaker 3", "Shravan Shekhar S. (1BM25CS518)", "Slides 9 – 12", "Top 15 Skills, 3-Year GenAI Trend, Role Heatmap, Salary Boxplot"],
        ["Speaker 4", "Shivkumar (1BM25CS517)", "Slides 13 – 16", "SDG Alignment (8, 4, 9), Conclusions, References, Q&A Closing"]
    ]

    tbl = doc.add_table(rows=len(table_data), cols=4)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_widths = [Inches(1.0), Inches(2.3), Inches(1.1), Inches(2.6)]

    for row_idx, row in enumerate(table_data):
        for col_idx, text in enumerate(row):
            cell = tbl.cell(row_idx, col_idx)
            cell.width = col_widths[col_idx]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if col_idx in [0, 2] else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.name = "Arial"
            if row_idx == 0:
                set_cell_background(cell, "1E3A8A")
                r.font.size = Pt(9.5)
                r.font.bold = True
                r.font.color.rgb = RGBColor(255, 255, 255)
            else:
                set_cell_background(cell, "FFFFFF" if row_idx % 2 != 0 else "F8FAFC")
                r.font.size = Pt(9)
                r.font.color.rgb = CLR_DARK

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # Speakers Content
    speakers = [
        {
            "num": "Speaker 1",
            "name": "Shirisha B R (1BM25CS516)",
            "range": "Slides 1 to 4 (Duration: ~2.5 Minutes)",
            "slides": [
                {
                    "title": "Slide 1: Title Slide (VTU & BMSCE Affiliation)",
                    "action": "Action: Stand upright, smile, make welcoming eye contact with the evaluators.",
                    "speech": (
                        "“Respected faculty and dear classmates, a very good morning to all of you.\n\n"
                        "Today, my teammates Akshatha, Shravan, Shivkumar, and I, Shirisha, are excited to present our "
                        "Data Exploration and Visualization project titled:\n"
                        "‘Employment and Skill-Gap Visualization: A 2023 to 2025 Study of the Indian Tech Job Market’.\n\n"
                        "We completed this study under the guidance of our course faculty in the Department of Computer Science "
                        "and Engineering at B.M.S. College of Engineering.”"
                    )
                },
                {
                    "title": "Slide 2: Abstract (Executive Summary)",
                    "action": "Action: Point smoothly toward the two overview cards on the screen.",
                    "speech": (
                        "“To give you a quick overview of our project:\n"
                        "Every year, lakhs of engineering students graduate, but many struggle to find the right job. "
                        "At the same time, companies say they cannot find candidates with the right skills.\n\n"
                        "To understand this problem with real data, we analyzed over 23,000 real job postings across India from 2023 to 2025.\n\n"
                        "Using Python and interactive visualization tools, we found two big things:\n"
                        "First, Python and SQL are non-negotiable foundations for almost every tech job.\n"
                        "Second, Generative AI and Docker have skyrocketed in demand. Our goal is to give students a clear, "
                        "data-backed roadmap of what skills the industry actually wants.”"
                    )
                },
                {
                    "title": "Slide 3: Introduction (Context & Role of Visualization)",
                    "action": "Action: Gesture toward the visual analytics points.",
                    "speech": (
                        "“Let us look at why this project matters today.\n"
                        "The Indian tech sector employs more than 50 lakh people and contributes heavily to our economy. "
                        "But technology is changing faster than ever.\n\n"
                        "In the past two years, companies moved away from routine maintenance coding and shifted heavily toward "
                        "AI, cloud computing, and automated data pipelines.\n\n"
                        "If we look at raw spreadsheets with 23,000 rows, it is impossible to see these patterns. "
                        "But through data visualization—such as heatmaps, trend lines, and boxplots—we can instantly see what skills "
                        "pay best, which cities hire the most, and where the biggest skill gaps exist.”"
                    )
                },
                {
                    "title": "Slide 4: Problem Statement (3 Key Barriers)",
                    "action": "Action: Point to the core blue statement box, then the 3 barrier cards below.",
                    "speech": (
                        "“Here is our core Problem Statement:\n"
                        "We set out to find out why fresh graduates face such a high barrier to entry, and how big the gap really is "
                        "between what colleges teach and what companies demand.\n\n"
                        "This problem comes down to three main pain points:\n"
                        "1. Curricular Lag: College syllabi often focus on traditional syntax and manual programming, while companies are looking for modern tools like Docker, Cloud, and Generative AI.\n"
                        "2. Information Gap: Students do not know the actual salary distributions or what top skills give the highest returns.\n"
                        "3. The Experience Wall: More than 45% of job openings ask for mid-to-senior experience, making it hard for freshers to get their first break.\n\n"
                        "Now, I hand over the presentation to my teammate Akshatha, who will explain our project objectives and dataset.”"
                    )
                }
            ]
        },
        {
            "num": "Speaker 2",
            "name": "Akshatha H R (1WN25CS029)",
            "range": "Slides 5 to 8 (Duration: ~2.5 Minutes)",
            "slides": [
                {
                    "title": "Slide 5: Project Objectives (10 Analytical Goals)",
                    "action": "Action: Acknowledge Shirisha with a nod, then turn to the evaluators.",
                    "speech": (
                        "“Thank you, Shirisha. Good morning, teachers.\n\n"
                        "To solve this problem systematically, we set 10 clear analytical objectives, divided into two groups:\n"
                        "On the left, we focus on skills and trends: identifying the top 15 skills, tracking their 3-year growth, "
                        "mapping skills to job roles, and measuring the exact fresher skill gap.\n\n"
                        "On the right, we focus on salaries and hiring patterns: looking at salary distributions, finding the highest-paying roles, "
                        "checking city-wise differences, and understanding remote vs on-site work modes.\n\n"
                        "Every single one of these 10 objectives is answered through our data and visualizations.”"
                    )
                },
                {
                    "title": "Slide 6: Dataset Description & Data Acquisition",
                    "action": "Action: Point to the dataset volume and coverage metrics.",
                    "speech": (
                        "“Moving to our data source:\n"
                        "We gathered our dataset from the Kaggle Tech Job Postings repository, verified against real public job portal data in India.\n\n"
                        "Here are the key dataset facts:\n"
                        "• It contains 23,200 verified, unique job postings.\n"
                        "• It covers three full years: 2023, 2024, and 2025.\n"
                        "• Each record has 12 standardized columns, including Job Role, Experience, Location, Salary, Work Mode, and Skills.\n"
                        "• In terms of location, Bengaluru leads with over 40% of all tech jobs, followed by Mumbai, Gurgaon, Pune, and Noida.”"
                    )
                },
                {
                    "title": "Slide 7: Tools and Technologies Used",
                    "action": "Action: Point to the 4 quadrants displaying the Python scientific stack.",
                    "speech": (
                        "“To carry out our complete pipeline, we used a 100% open-source Python stack:\n"
                        "• Python, Pandas, and NumPy for high-speed data cleaning, mathematical calculations, and grouping.\n"
                        "• Matplotlib and Seaborn to produce high-resolution, publication-grade 300 DPI charts.\n"
                        "• Plotly and Streamlit to build a two-stage Clean Light Mode web app—starting with a Project Details overview before entering a 9-tab interactive dashboard with per-graph explanations.\n"
                        "• scikit-learn and SciPy for our HistGradientBoosting salary predictor, K-Means 4-cluster segmentation, Kruskal-Wallis H-Test, and Resume AI.\n"
                        "• And python-docx and python-pptx to generate our official academic report and presentation slides.”"
                    )
                },
                {
                    "title": "Slide 8: Data Preprocessing Pipeline",
                    "action": "Action: Point to the audit table on the left, then the 5-stage pipeline on the right.",
                    "speech": (
                        "“Real-world job data is always messy, so we built a 5-stage cleaning pipeline:\n"
                        "As you can see in our audit table on the left:\n"
                        "1. We removed duplicate listings to keep exactly 23,200 clean rows.\n"
                        "2. We merged spelling variations—for example, merging 1,903 entries of ‘Bangalore’ into ‘Bengaluru’.\n"
                        "3. We parsed text salary ranges like ‘12 to 18 LPA’ into a clean numeric midpoint column, and converted experience strings into decimal years.\n"
                        "4. We grouped experience into 4 clear tiers: Fresher, Junior, Mid-Level, and Senior.\n"
                        "5. Finally, for jobs with undisclosed salaries, we imputed values using the median salary of that exact role and experience tier.\n\n"
                        "Now, I invite Shravan to take you through our visual exploration and analytical findings.”"
                    )
                }
            ]
        },
        {
            "num": "Speaker 3",
            "name": "Shravan Shekhar S. (1BM25CS518)",
            "range": "Slides 9 to 12 (Duration: ~3.0 Minutes)",
            "slides": [
                {
                    "title": "Slide 9: Univariate Analysis (Chart 1 — Top 15 Technical Skills)",
                    "action": "Action: Point directly to the horizontal bars on Chart 1.",
                    "speech": (
                        "“Thank you, Akshatha. Good morning, professors.\n\n"
                        "Let us look at our first major visualization: the Top 15 Most Demanded Technical Skills.\n"
                        "We chose a horizontal bar chart because it allows clear ranking with exact numbers.\n\n"
                        "What does the data show?\n"
                        "• Python is ranked number 1, appearing in 32.5% of all job ads (over 7,500 jobs).\n"
                        "• SQL is a very close number 2 at 31.8%, followed by Machine Learning at 27%.\n"
                        "• Notice that modern AI skills—GenAI and LLMs—have already entered the top 5, appearing in over 21% of all job descriptions!\n\n"
                        "Key takeaway: Python plus SQL is the mandatory foundation. You cannot enter modern software or data roles without them.”"
                    )
                },
                {
                    "title": "Slide 10: Bivariate Analysis (Chart 3 — 3-Year Technical Skill Evolution)",
                    "action": "Action: Trace the upward trajectory of Docker (brown line) and GenAI (red line).",
                    "speech": (
                        "“Next, we wanted to see how skill demand changed over time from 2023 to 2025.\n"
                        "We used a multi-line graph with markers to compare yearly trajectories.\n\n"
                        "Look at the remarkable contrast here:\n"
                        "• Python and SQL lines stay flat and steady at around 32%. They are timeless bedrock skills.\n"
                        "• But look at the red line for Generative AI: it was only 2.8% in 2023, jumped to 25% in 2024, and reached 35.5% in 2025—that is a 13-fold increase!\n"
                        "• Even more exciting, look at the brown line for Docker: it jumped to 38.3% in 2025.\n\n"
                        "What this tells us: In 2024, companies rushed to adopt AI. In 2025, they need engineers who can package and deploy those AI models using Docker containers.”"
                    )
                },
                {
                    "title": "Slide 11: Multivariate Analysis (Chart 5 — Skill × Role Co-occurrence Heatmap)",
                    "action": "Action: Point to the distinct dark blue clusters on the heatmap.",
                    "speech": (
                        "“On Slide 11, we ran a multivariate analysis using an annotated Co-occurrence Heatmap.\n"
                        "This maps which specific skills are required for each of the 6 core tech job roles.\n\n"
                        "Notice the distinct color clusters:\n"
                        "• For Machine Learning Engineers and Data Scientists, the heatmap shows dark blue in Python (39%), ML (70%), and GenAI (41%).\n"
                        "• But for Data Analysts and Business Analysts, the demand shifts completely to SQL (48%), Data Analysis (57%), Power BI, and Excel.\n\n"
                        "Conclusion: The tech market is clearly divided. ML engineers need strong programming and algorithms, while data analysts need data extraction and business reporting.”"
                    )
                },
                {
                    "title": "Slide 12: Statistical Summary & Compensation Matrix (Chart 2 & Table)",
                    "action": "Action: Point to the statistics table at top left, then the salary boxplot below.",
                    "speech": (
                        "“Now, let us examine compensation and salaries in Slide 12.\n"
                        "At the top, our descriptive statistics table shows:\n"
                        "• The overall mean salary is ₹25.6 LPA, and the median is ₹24.1 LPA.\n\n"
                        "Looking at the boxplot below:\n"
                        "• Machine Learning Engineers earn the highest, with a median of ₹37.15 LPA, followed by Data Scientists at ₹34.50 LPA.\n"
                        "• We also observed a huge career multiplier: Senior professionals with 6+ years experience earn over 4.8 times more than entry-level freshers.\n"
                        "• Geographically, Bengaluru offers the highest compensation, with a median of ₹28.35 LPA.\n\n"
                        "I now hand over to Shivkumar, who will present our SDG impact, conclusions, and wrap up.”"
                    )
                }
            ]
        },
        {
            "num": "Speaker 4",
            "name": "Shivkumar (1BM25CS517)",
            "range": "Slides 13 to 16 (Duration: ~2.5 Minutes)",
            "slides": [
                {
                    "title": "Slide 13: SDG Report (UN Sustainable Development Goals)",
                    "action": "Action: Acknowledge Shravan, then present the 3 SDG cards.",
                    "speech": (
                        "“Thank you, Shravan. Good morning, respected teachers.\n\n"
                        "Our project directly aligns with three United Nations Sustainable Development Goals:\n"
                        "1. SDG 8 (Decent Work & Economic Growth): By analyzing 23,200 postings, we provide salary transparency so graduates know their true market worth.\n"
                        "2. SDG 4 (Quality Education): We pinpoint the exact technologies—like Docker and GenAI—that engineering colleges must add to lab syllabi to make students job-ready.\n"
                        "3. SDG 9 (Industry & Innovation): We encourage open-source data analytics that support India's transition into a global AI innovation hub.”"
                    )
                },
                {
                    "title": "Slide 14: Conclusion, Learnings & Future Scope",
                    "action": "Action: Point to the two cards: Key Discoveries and Future Directions.",
                    "speech": (
                        "“To summarize our major learnings and conclusions:\n"
                        "• Dual-Stack Rule: Python and SQL are the foundation of any tech career.\n"
                        "• Deployment is King: Learning how to build a model is no longer enough; students must know how to containerize it with Docker and deploy it on Cloud like AWS.\n"
                        "• Fresher Strategy: Because companies favor experienced candidates, students can bypass the experience barrier by building publicly visible GitHub projects and live web apps.\n\n"
                        "Future Scope:\n"
                        "While our dashboard already includes an ML salary predictor, K-Means clustering, and a Resume AI matcher, in the future we plan to connect live job-board APIs for daily streaming updates and extend our Resume AI to parse multi-page PDF and DOCX résumés.”"
                    )
                },
                {
                    "title": "Slide 15: References & Open-Source Repositories",
                    "action": "Action: Briefly indicate the citations and GitHub link.",
                    "speech": (
                        "“Here are our references:\n"
                        "We utilized the Kaggle India Tech Job Postings dataset, validated our findings against the NASSCOM 2025 Strategic Review, and followed the United Nations SDG framework.\n\n"
                        "Our complete project code—including data cleaning scripts, chart generation, and the Streamlit dashboard—is hosted and fully documented on GitHub.”"
                    )
                },
                {
                    "title": "Slide 16: Thank You & Technical Discussion",
                    "action": "Action: Face the evaluators with confidence, smile, and invite questions.",
                    "speech": (
                        "“To conclude, this project has given us deep practical experience in data cleaning, exploratory analysis, publication-grade visualization, and interactive web dashboarding.\n\n"
                        "On behalf of our entire team—Shirisha, Akshatha, Shravan, and myself—we thank our guide and the department for this opportunity.\n\n"
                        "We are now ready and happy to answer your questions. Thank you very much!”"
                    )
                }
            ]
        }
    ]

    for spk in speakers:
        doc.add_page_break()

        # Speaker Header
        p_sh = doc.add_paragraph()
        p_sh.paragraph_format.space_before = Pt(12)
        p_sh.paragraph_format.space_after = Pt(2)
        r_sh = p_sh.add_run(f"{spk['num']}: {spk['name']}")
        r_sh.font.name = "Arial"
        r_sh.font.size = Pt(15)
        r_sh.font.bold = True
        r_sh.font.color.rgb = CLR_NAVY

        p_rg = doc.add_paragraph()
        p_rg.paragraph_format.space_after = Pt(12)
        r_rg = p_rg.add_run(spk['range'])
        r_rg.font.name = "Arial"
        r_rg.font.size = Pt(10)
        r_rg.font.italic = True
        r_rg.font.color.rgb = CLR_BLUE

        for sl in spk['slides']:
            # Slide Header
            p_sl = doc.add_paragraph()
            p_sl.paragraph_format.space_before = Pt(8)
            p_sl.paragraph_format.space_after = Pt(2)
            r_sl = p_sl.add_run(sl['title'])
            r_sl.font.name = "Arial"
            r_sl.font.size = Pt(11.5)
            r_sl.font.bold = True
            r_sl.font.color.rgb = CLR_DARK

            # Action
            p_ac = doc.add_paragraph()
            p_ac.paragraph_format.space_after = Pt(4)
            r_ac = p_ac.add_run(sl['action'])
            r_ac.font.name = "Arial"
            r_ac.font.size = Pt(9.5)
            r_ac.font.italic = True
            r_ac.font.color.rgb = CLR_SLATE

            # Speech Box (Table Callout)
            callout = doc.add_table(rows=1, cols=1)
            callout.alignment = WD_TABLE_ALIGNMENT.CENTER
            c_cell = callout.cell(0, 0)
            c_cell.width = Inches(7.0)
            set_cell_background(c_cell, "F8FAFC")
            set_cell_margins(c_cell, top=140, bottom=140, left=180, right=180)
            
            p_box = c_cell.paragraphs[0]
            p_box.paragraph_format.space_before = Pt(2)
            p_box.paragraph_format.space_after = Pt(2)
            p_box.paragraph_format.line_spacing = 1.2
            r_box = p_box.add_run(sl['speech'])
            r_box.font.name = "Arial"
            r_box.font.size = Pt(10)
            r_box.font.color.rgb = CLR_SPEECH

            doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # Page Break for Viva Defense Guide
    doc.add_page_break()
    p_vh = doc.add_paragraph()
    p_vh.paragraph_format.space_before = Pt(12)
    p_vh.paragraph_format.space_after = Pt(6)
    r_vh = p_vh.add_run("Quick Viva / Q&A Defense Guide for Each Member")
    r_vh.font.name = "Arial"
    r_vh.font.size = Pt(15)
    r_vh.font.bold = True
    r_vh.font.color.rgb = CLR_NAVY

    p_vs = doc.add_paragraph()
    p_vs.paragraph_format.space_after = Pt(12)
    r_vs = p_vs.add_run("If the faculty asks questions during or after the seminar, here is who should answer what in simple words:")
    r_vs.font.name = "Arial"
    r_vs.font.size = Pt(10)
    r_vs.font.color.rgb = CLR_SLATE

    viva_qa = [
        ("Shirisha B R (Speaker 1)", [
            ("Q: Why did you pick the 2023 to 2025 timeline?",
             "Answer: “Because 2023 was the post-pandemic hiring stabilization, 2024 was the massive Generative AI explosion, and 2025 is when companies began deploying containerized AI solutions at scale.”"),
            ("Q: What is the main societal benefit of this project?",
             "Answer: “It solves information asymmetry. Students usually do not know what skills companies pay for. This gives them concrete proof of what to study.”")
        ]),
        ("Akshatha H R (Speaker 2)", [
            ("Q: Why did you impute salaries instead of dropping nulls?",
             "Answer: “Dropping rows would destroy real skill data. By grouping by Job Role and Experience Tier and imputing median salaries, we preserved the complete skill distribution without distorting wage statistics.”"),
            ("Q: Why did you normalize Bangalore to Bengaluru?",
             "Answer: “Raw data had 1,903 rows spelled ‘Bangalore’ and 7,516 spelled ‘Bengaluru’. Merging them gave the accurate total of 9,419 jobs for our city.”")
        ]),
        ("Shravan Shekhar S. (Speaker 3)", [
            ("Q: Why are Python and SQL still #1 despite all the new AI tools?",
             "Answer: “Because all modern AI frameworks and data libraries run on Python, and SQL is the universal language needed to extract data from corporate databases before any AI model can run.”"),
            ("Q: What does the Heatmap tell a student who wants to be a Data Analyst?",
             "Answer: “It shows they do not need heavy deep learning or complex algorithms. They should master SQL (48% demand), Data Analysis (57%), Excel, and Power BI.”")
        ]),
        ("Shivkumar (Speaker 4)", [
            ("Q: What is your #1 practical advice for a BMSCE fresher?",
             "Answer: “Do not just earn certificate badges. Build a complete project, package it inside a Docker container, deploy it live on cloud, and share the link on your resume to break the senior-only hiring barrier.”"),
            ("Q: How does this project align with SDG 8?",
             "Answer: “Target 8.6 is reducing youth unemployment. By showing the exact skill bottlenecks holding back freshers, we help graduates become employable faster.”")
        ])
    ]

    for member, qas in viva_qa:
        p_m = doc.add_paragraph()
        p_m.paragraph_format.space_before = Pt(8)
        p_m.paragraph_format.space_after = Pt(2)
        r_m = p_m.add_run(f"For {member}")
        r_m.font.name = "Arial"
        r_m.font.size = Pt(11)
        r_m.font.bold = True
        r_m.font.color.rgb = CLR_BLUE

        for q, a in qas:
            p_q = doc.add_paragraph()
            p_q.paragraph_format.left_indent = Inches(0.2)
            p_q.paragraph_format.space_after = Pt(2)
            r_q = p_q.add_run(q)
            r_q.font.name = "Arial"
            r_q.font.size = Pt(9.5)
            r_q.font.bold = True
            r_q.font.color.rgb = CLR_DARK

            p_a = doc.add_paragraph()
            p_a.paragraph_format.left_indent = Inches(0.4)
            p_a.paragraph_format.space_after = Pt(6)
            r_a = p_a.add_run(a)
            r_a.font.name = "Arial"
            r_a.font.size = Pt(9.5)
            r_a.font.italic = True
            r_a.font.color.rgb = CLR_SLATE

    doc_out = "PRESENTATION_SCRIPT.docx"
    doc.save(doc_out)
    print(f"[OK] Word script document created: {doc_out} ({os.path.getsize(doc_out):,} bytes)")

    # Export to PDF via Word COM
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    doc_path = os.path.abspath(doc_out)
    pdf_out = os.path.abspath("PRESENTATION_SCRIPT.pdf")
    doc_com = word.Documents.Open(doc_path)
    doc_com.SaveAs(pdf_out, 17) # 17 = wdFormatPDF
    doc_com.Close()
    word.Quit()
    print(f"[OK] Presentation script PDF created: {pdf_out} ({os.path.getsize(pdf_out):,} bytes)")

if __name__ == "__main__":
    create_script_document()
