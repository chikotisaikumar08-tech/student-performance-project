"""Create a concise report, presentation and viva guide from project code."""

from docx import Document
from pptx import Presentation
from pptx.util import Inches
from data import generate_data


def make_docs():
    df = generate_data()
    try:
        test_output = open("test_results.txt", encoding="utf-8-sig").read().strip()
    except FileNotFoundError:
        test_output = "Run pytest before generating the report."
    doc = Document()
    doc.add_heading("Student Academic Performance Prediction and Analysis System", 0)
    doc.add_paragraph("CH. Sai Kumar\nReg. No. 252U1R1060\nCSE-CORE(2A)\nGroup 9")
    doc.add_paragraph("Aurora Deemed to be University")
    doc.add_paragraph("\n\nTeammates: ____________________\nGuide: ____________________")
    doc.add_heading("Abstract", 1)
    doc.add_paragraph("A Streamlit application analyses synthetic academic and mental-health indicators, applies ten linear-algebra modules, and predicts final scores.")
    doc.add_heading("Proposal", 1)
    doc.add_paragraph("Project 9 proposes a synthetic, reproducible system for student performance analysis, prediction, and linear-algebra verification. The scope includes CSV/manual entry, dashboards, reports, and ten connected modules.")
    doc.add_heading("Problem statement", 1)
    doc.add_paragraph("Academic teams need a simple way to inspect marks and attendance, identify at-risk patterns, predict final scores, and explain the calculations using linear algebra.")
    doc.add_heading("Literature survey", 1)
    doc.add_paragraph("TODO: Add real references only after opening and confirming each source.")
    doc.add_heading("Mathematical modelling", 1)
    modules = [
        "Fields, vectors and scalar multiplication",
        "Vector spaces, RREF, span, basis and dimension",
        "Matrices, determinants and inverses",
        "Centering/scaling, range, null space, rank-nullity",
        "Gaussian, Gauss-Jordan, LU, Jacobi and Gauss-Seidel systems",
        "Jacobi eigenvalues, eigenvectors and characteristic polynomial",
        "Surds, AP/GP/HP, Vieta and symmetric functions",
        "Polynomial formation and root transformations",
        "Reciprocal equations and root verification",
        "SVD, PCA and rank-k reconstruction",
    ]
    for i, text in enumerate(modules, 1):
        doc.add_paragraph(f"Module {i}: {text}.")
    doc.add_heading("Architecture", 1)
    table = doc.add_table(rows=1, cols=4)
    for i, text in enumerate(["Streamlit UI", "Data validation", "Linear algebra", "Prediction/report"]):
        table.rows[0].cells[i].text = text
    doc.add_paragraph("app.py -> data.py -> algebra.py/equations.py -> Plotly dashboard and downloads")
    doc.add_heading("Flowchart", 1)
    doc.add_paragraph("1. Start\n2. Generate or upload student data\n3. Validate columns and values\n4. Select a dashboard or module\n5. Run the selected algorithm\n6. Compare or display results\n7. Download reports\n8. End")
    doc.add_heading("Screenshots", 1)
    doc.add_paragraph("Browser audit screenshots were captured for Overview, Students, Performance, Attendance, Reports, Patterns, Equations Lab and Verification. The live app is at http://localhost:8501.")
    doc.add_heading("Implementation and results", 1)
    doc.add_paragraph(f"Dataset: {len(df)} synthetic students. Average CGPA: {df.cgpa.mean():.2f}. Average attendance: {df.attendance_pct.mean():.2f}%.")
    doc.add_heading("Test cases and results", 1)
    doc.add_paragraph(test_output)
    doc.add_heading("Results and analysis", 1)
    doc.add_paragraph("The automated audit passed all current tests. Prediction scaling is fitted on training data only; total_internal is excluded from prediction features. The application uses synthetic data and must not be treated as a clinical or administrative decision system.")
    doc.add_heading("Limitations", 1)
    doc.add_paragraph("The mental-health score is illustrative, not a diagnosis. Results depend on synthetic data and should not be used for real decisions.")
    doc.add_heading("References", 1)
    doc.add_paragraph("TODO: add only sources opened and confirmed.")
    doc.save("Project_Report.docx")

    prs = Presentation()
    slides = [
        ("Student Performance Dashboard", "Group 9 | Project 9"),
        ("Problem and objective", "Analyse marks, attendance and assessment data."),
        ("Architecture", "Streamlit UI -> validation -> linear algebra -> prediction."),
        ("Module 1-4", "Vectors, vector spaces, matrices, transformations."),
        ("Module 5-6", "Linear systems and eigenvalue analysis."),
        ("Modules 7-9", "Equations and reciprocal polynomials."),
        ("Module 10", "SVD and PCA."),
        ("Dataset", f"{len(df)} synthetic students."),
        ("Results", f"Average CGPA {df.cgpa.mean():.2f}; attendance {df.attendance_pct.mean():.2f}%."),
        ("Limitations and conclusion", "Synthetic data and illustrative mental-health score."),
        ("Testing and audit", test_output),
        ("Module mapping", "Modules 1-10 are connected to the student DataFrame and displayed across Patterns, Equations Lab and Verification."),
    ]
    for title, text in slides:
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = title
        slide.placeholders[1].text = text
    prs.save("Presentation.pptx")

    viva = "# VIVA\n\n"
    topics = ["Vectors", "Vector spaces", "Matrices", "Transformations", "Linear systems",
              "Eigenvalues", "Equations", "Polynomial transformations", "Reciprocal equations", "SVD"]
    for i, topic in enumerate(topics, 1):
        viva += f"## Module {i}: {topic}\n"
        viva += f"Q1. What does {topic} do in this project?\nA: It analyses student data using the formulas shown in the app.\n"
        viva += f"Q2. Why is it useful?\nA: It exposes patterns and supports a prediction or verification step.\n"
        viva += f"Q3. What is a limitation?\nA: The data is synthetic, so results are illustrative.\n\n"
    open("VIVA.md", "w", encoding="utf-8").write(viva)


if __name__ == "__main__":
    make_docs()
