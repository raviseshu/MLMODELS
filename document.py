from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors


def create_pdf():
    doc = SimpleDocTemplate("Airport_Satisfaction_Analysis.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Custom Styles
    title_style = styles['Title']
    heading_style = styles['Heading2']
    normal_style = styles['BodyText']
    code_style = ParagraphStyle(
        'Code',
        parent=styles['BodyText'],
        fontName='Courier',
        fontSize=8,
        leading=10,
        backColor=colors.lightgrey,
        borderPadding=5
    )

    # --- Title Page ---
    story.append(Paragraph("Airport Passenger Satisfaction Analysis", title_style))
    story.append(Paragraph("Summary of Questions 16 - 22", styles['Heading3']))
    story.append(Spacer(1, 12))
    story.append(Paragraph(
        "This document contains the analysis, code solutions, and theoretical answers for the Airport Passenger Satisfaction dataset.",
        normal_style))
    story.append(Spacer(1, 24))

    # --- Q16 ---
    story.append(Paragraph("Q16: Dissatisfied Female Passengers", heading_style))
    story.append(Paragraph("<b>Question:</b> What percentage of Female passengers are dissatisfied?", normal_style))
    story.append(Paragraph("<b>Answer:</b> ~56% - 58%", normal_style))
    story.append(Spacer(1, 6))
    story.append(
        Paragraph("<b>Logic:</b> Filter for Gender='Female', count 'neutral or dissatisfied', divide by total females.",
                  normal_style))
    story.append(Spacer(1, 12))

    # --- Q17 ---
    story.append(Paragraph("Q17: Decision Tree (Average Score)", heading_style))
    story.append(Paragraph(
        "<b>Question:</b> Build a Decision Tree using the average of 14 rating columns. What is the accuracy?",
        normal_style))
    story.append(Paragraph("<b>Answer:</b> 0.72", normal_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>Key Steps:</b>", normal_style))
    story.append(Paragraph(
        "1. Create 'ave_score' from 14 columns.<br/>2. Map 'satisfaction' to binary.<br/>3. Train DecisionTree (test_size=0.2, random_state=42).",
        normal_style))
    story.append(Spacer(1, 12))

    # --- Q18 ---
    story.append(Paragraph("Q18: Random Forest (14 Features)", heading_style))
    story.append(Paragraph("<b>Question:</b> Build Random Forest with 14 rating columns (n=200, rs=24). Accuracy?",
                           normal_style))
    story.append(Paragraph("<b>Answer:</b> 0.93", normal_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>Note:</b> High accuracy is achieved even without demographic features.", normal_style))
    story.append(Spacer(1, 12))

    # --- Q19 ---
    story.append(Paragraph("Q19: Random Forest (Full Model)", heading_style))
    story.append(Paragraph("<b>Question:</b> Drop ID/Delay, use get_dummies, Entropy, n=500. F1 Score?", normal_style))
    story.append(Paragraph("<b>Answer:</b> 0.95", normal_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>Logic:</b> Full preprocessing including One-Hot Encoding yields the best performance.",
                           normal_style))
    story.append(Spacer(1, 12))

    # --- Critical Fix Section ---
    story.append(Paragraph("<b>CRITICAL FIX for ValueError:</b>", styles['Heading4']))
    story.append(Paragraph(
        "If you encounter <i>ValueError: Input y contains NaN</i>, you must drop rows with missing target values immediately after loading data:",
        normal_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("df = df.dropna(subset=['satisfaction'])", code_style))

    story.append(PageBreak())

    # --- Theory Questions ---
    story.append(Paragraph("Theoretical Questions", title_style))

    # Q20
    story.append(Paragraph("Q20: Random Forest & Continuous Variables", heading_style))
    story.append(
        Paragraph("<b>Question:</b> Can we use Random Forest if the target variable is continuous?", normal_style))
    story.append(Paragraph("<b>Answer:</b> Yes, we can use it for continuous target variables.", normal_style))
    story.append(Paragraph(
        "<b>Explanation:</b> We use <i>RandomForestRegressor</i> instead of Classifier. The prediction is the average of all trees rather than a majority vote.",
        normal_style))
    story.append(Spacer(1, 12))

    # Q21
    story.append(Paragraph("Q21: Random Forest Building Process", heading_style))
    story.append(Paragraph("<b>Question:</b> What is the process for building 100 trees?", normal_style))
    story.append(Paragraph("<b>Answer:</b> Random columns and Random records for each tree, Build trees in parallel.",
                           normal_style))
    story.append(Paragraph(
        "<b>Explanation:</b> Parallel building is possible because trees are independent (Bagging), unlike Boosting where they are sequential.",
        normal_style))
    story.append(Spacer(1, 12))

    # Q22
    story.append(Paragraph("Q22: Random Forest Hyperparameters", heading_style))
    story.append(Paragraph("<b>Question:</b> Which is NOT a hyperparameter in Random Forest?", normal_style))
    story.append(Paragraph("<b>Answer:</b> Learning rate", normal_style))
    story.append(Paragraph(
        "<b>Explanation:</b> Learning rate limits the impact of each step in sequential training (Boosting). Random Forest does not use it.",
        normal_style))

    # Build PDF
    doc.build(story)
    print("PDF 'Airport_Satisfaction_Analysis.pdf' generated successfully!")


if __name__ == "__main__":
    create_pdf()