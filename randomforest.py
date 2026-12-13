from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors


def create_rf_pdf():
    doc = SimpleDocTemplate("Random_Forest_Guide.pdf", pagesize=letter)
    styles = getSampleStyleSheet()
    story = []

    # Title
    story.append(Paragraph("Guide to Random Forests", styles['Title']))
    story.append(Spacer(1, 12))

    # 1. Definition
    story.append(Paragraph("<b>1. What are Random Forests?</b>", styles['Heading2']))
    story.append(Paragraph(
        "Random Forests are ensemble methods that build multiple decision trees and aggregate "
        "their predictions. This approach dramatically improves performance and reduces the "
        "risk of overfitting compared to single decision trees.", styles['BodyText']
    ))  # [cite: 98, 99]
    story.append(Spacer(1, 12))

    # 2. How They Work
    story.append(Paragraph("<b>2. How They Work</b>", styles['Heading2']))
    story.append(Paragraph(
        "The algorithm follows a four-step process:", styles['BodyText']
    ))

    steps = [
        "<b>Bootstrap Sampling:</b> Create multiple random subsets of the training data.",  # [cite: 101]
        "<b>Independent Building:</b> Build independent decision trees on each subset.",  # [cite: 102]
        "<b>Feature Randomness:</b> Introduce randomness by selecting a random subset of features at each split.",
        # [cite: 103]
        "<b>Aggregation:</b> Aggregate predictions using a majority vote for classification or averaging for regression."
        # [cite: 104]
    ]

    # Create list for steps
    list_items = [ListItem(Paragraph(step, styles['BodyText'])) for step in steps]
    story.append(ListFlowable(list_items, bulletType='bullet', start='•'))
    story.append(Spacer(1, 12))

    # 3. Advantages
    story.append(Paragraph("<b>3. Key Advantages</b>", styles['Heading2']))
    advantages = [
        "Significantly reduces overfitting compared to single trees.",  # [cite: 106]
        "Handles non-linear relationships well.",  # [cite: 107]
        "Provides feature importance rankings.",  # [cite: 108]
        "Robust to outliers and missing values.",  # [cite: 109]
        "Parallelizable for large datasets."  # [cite: 110]
    ]

    adv_items = [ListItem(Paragraph(adv, styles['BodyText'])) for adv in advantages]
    story.append(ListFlowable(adv_items, bulletType='bullet', start='•'))
    story.append(Spacer(1, 12))

    # 4. Implementation
    story.append(Paragraph("<b>4. Implementation</b>", styles['Heading2']))
    story.append(Paragraph(
        "Random Forests are widely implemented in data science workflows. In Python's "
        "scikit-learn library, they are available as:", styles['BodyText']
    ))  # [cite: 97, 111]

    implementations = [
        "<b>RandomForestClassifier</b>: For classification tasks.",  # [cite: 111]
        "<b>RandomForestRegressor</b>: For regression tasks."  # [cite: 111]
    ]
    imp_items = [ListItem(Paragraph(imp, styles['BodyText'])) for imp in implementations]
    story.append(ListFlowable(imp_items, bulletType='bullet', start='•'))

    # Build PDF
    doc.build(story)
    print("PDF 'Random_Forest_Guide.pdf' generated successfully!")


if __name__ == "__main__":
    create_rf_pdf()