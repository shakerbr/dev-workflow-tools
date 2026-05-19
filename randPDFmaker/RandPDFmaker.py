from faker import Faker
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, PageBreak, Image, Table, TableStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
import re
import os
import requests
import random
from io import BytesIO
import matplotlib.pyplot as plt
import numpy as np
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import Frame, PageTemplate, BaseDocTemplate, NextPageTemplate

# Function to get a random image from Unsplash
def get_random_image(query):
    try:
        # Using Unsplash Source API (doesn't require authentication)
        response = requests.get(f"https://source.unsplash.com/800x600/?{query}", allow_redirects=True)
        return Image(BytesIO(response.content), width=6*inch, height=4*inch)
    except:
        return None

# Function to create a sample chart
def create_chart(title):
    plt.figure(figsize=(8, 6))
    categories = ['Category A', 'Category B', 'Category C', 'Category D']
    values = np.random.randint(10, 100, size=4)
    
    plt.bar(categories, values)
    plt.title(title)
    plt.ylabel('Value')
    
    # Save to BytesIO
    img_data = BytesIO()
    plt.savefig(img_data, format='png')
    plt.close()
    img_data.seek(0)
    return Image(img_data, width=6*inch, height=4*inch)

# Function to create header and footer
def header_footer(canvas, doc):
    canvas.saveState()
    
    # Header
    canvas.setFont('Helvetica-Bold', 10)
    canvas.drawString(72, 800, doc.title)
    canvas.drawRightString(540, 800, datetime.now().strftime("%B %d, %Y"))
    canvas.line(72, 797, 540, 797)
    
    # Footer
    canvas.setFont('Helvetica', 9)
    canvas.drawString(72, 30, f"Generated Document - Page {canvas.getPageNumber()}")
    canvas.line(72, 40, 540, 40)
    
    canvas.restoreState()

# Initialize Faker with more diverse content
fake = Faker()
Faker.seed(0)  # For reproducibility
random.seed(0)

# Create a folder with the current date and time
folder_name = datetime.now().strftime("%Y-%m-%d-%H-%M-%S")
cwd = os.path.join(os.path.join(os.getcwd(), "Made"), folder_name)
os.makedirs(cwd, exist_ok=True)

# Some inspirational quotes for diversity
quotes = [
    "Innovation distinguishes between a leader and a follower. - Steve Jobs",
    "The future depends on what you do today. - Mahatma Gandhi",
    "Success is not final, failure is not fatal. - Winston Churchill",
    "The only way to do great work is to love what you do. - Steve Jobs",
    "Change is the only constant in life. - Heraclitus"
]

for i in range(5):
    # Generate structured academic content
    title = fake.catch_phrase()
    subtitle = fake.sentence(nb_words=8)
    author = fake.name()
    date = datetime.now().strftime("%B %d, %Y")
    abstract = fake.paragraph(nb_sentences=3)
    introduction = fake.paragraph(nb_sentences=5)
    body = [fake.paragraph(nb_sentences=6) for _ in range(3)]
    conclusion = fake.paragraph(nb_sentences=4)
    references = [f"{fake.last_name()}, {fake.first_name()[0]}. ({fake.year()}). {fake.catch_phrase()}. {fake.company()} Publishing." for _ in range(4)]

    # Get filename from first paragraph
    def get_filename(text):
        words = re.findall(r'\b\w+\b', text)
        return "_".join(words[:3]).lower() + ".pdf"

    filename = get_filename(title)
    filepath = os.path.join(cwd, filename)

    # Set up document with header and footer
    class DocumentTemplate(BaseDocTemplate):
        def __init__(self, filename, **kw):
            super().__init__(filename, **kw)
            template = PageTemplate('normal', [Frame(
                self.leftMargin, self.bottomMargin + 50,
                self.width, self.height - 120,
                id='normal'
            )], onPage=header_footer)
            self.addPageTemplates([template])
    
    doc = DocumentTemplate(filepath, pagesize=A4,
                         rightMargin=72, leftMargin=72,
                         topMargin=72, bottomMargin=72,
                         title=title)

    # Enhanced Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("CustomTitle", parent=styles["Title"],
                                fontSize=24, spaceAfter=30, textColor=colors.HexColor('#2C3E50'))
    subtitle_style = ParagraphStyle("Subtitle", parent=styles["Normal"],
                                  fontSize=16, textColor=colors.HexColor('#7F8C8D'),
                                  spaceAfter=20, alignment=TA_CENTER)
    author_style = ParagraphStyle("Author", parent=styles["Normal"],
                                fontSize=12, textColor=colors.HexColor('#34495E'),
                                spaceAfter=20, alignment=TA_CENTER)
    section_title_style = ParagraphStyle("SectionTitle", parent=styles["Heading2"],
                                       fontSize=16, textColor=colors.HexColor('#2980B9'),
                                       spaceBefore=20, spaceAfter=15)
    text_style = ParagraphStyle("CustomBody", parent=styles["BodyText"],
                               fontSize=11, leading=14, spaceBefore=8, spaceAfter=8)
    reference_style = ParagraphStyle("Reference", parent=styles["Normal"],
                                   fontSize=10, leftIndent=20, leading=12,
                                   textColor=colors.HexColor('#666666'))
    quote_style = ParagraphStyle("Quote", parent=styles["Normal"],
                               fontSize=11, leftIndent=30, rightIndent=30,
                               spaceAfter=20, spaceBefore=20,
                               textColor=colors.HexColor('#16A085'),
                               alignment=TA_CENTER)

    # Build PDF content
    story = []

    # Title section with enhanced styling
    story.append(Paragraph(title, title_style))
    story.append(Paragraph(subtitle, subtitle_style))
    story.append(Paragraph(f"{author}", author_style))
    story.append(Paragraph(f"{date}", author_style))
    
    # Add a random inspirational quote
    story.append(Paragraph(random.choice(quotes), quote_style))
    story.append(Spacer(1, 0.3 * inch))

    # Add a relevant image
    title_image = get_random_image("+".join(title.split()[:2]))
    if title_image:
        story.append(title_image)
        story.append(Paragraph("Figure 1: Related to " + title, subtitle_style))
    story.append(Spacer(1, 0.3 * inch))

    # Abstract with enhanced formatting
    story.append(Paragraph("Abstract", section_title_style))
    story.append(Paragraph(abstract, text_style))
    
    # Add key points as bullet points
    key_points = [fake.sentence() for _ in range(3)]
    story.append(Paragraph("Key Points:", section_title_style))
    
    # Create bullet points using simple paragraphs with bullet character
    for point in key_points:
        story.append(Paragraph(
            f"• {point}",
            ParagraphStyle(
                'bullet',
                parent=text_style,
                leftIndent=35,
                firstLineIndent=0,
                spaceBefore=5,
                spaceAfter=5
            )
        ))
    story.append(Spacer(1, 0.2 * inch))

    # Introduction with data visualization
    story.append(Paragraph("Introduction", section_title_style))
    story.append(Paragraph(introduction, text_style))
    
    # Add a relevant chart
    chart = create_chart("Data Analysis")
    if chart:
        story.append(chart)
        story.append(Paragraph("Figure 2: Statistical Analysis", subtitle_style))
    story.append(Spacer(1, 0.2 * inch))

    # Body with enhanced formatting and visuals
    story.append(Paragraph("Main Content", section_title_style))
    
    # Create a table with some sample data
    data = [[fake.word().title(), fake.random_number(digits=3), fake.word().title()] for _ in range(4)]
    data.insert(0, ["Category", "Value", "Impact"])  # Header row
    
    table = Table(data, colWidths=[2*inch, 1.5*inch, 2*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2980B9')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ECF0F1')),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#BDC3C7'))
    ]))
    
    story.append(table)
    story.append(Spacer(1, 0.2 * inch))
    
    # Add body paragraphs with enhanced formatting
    for idx, paragraph in enumerate(body, 1):
        story.append(Paragraph(f"Section {idx}", ParagraphStyle(
            f"Section{idx}",
            parent=text_style,
            fontSize=12,
            textColor=colors.HexColor('#2C3E50'),
            spaceBefore=15
        )))
        story.append(Paragraph(paragraph, text_style))
        story.append(Spacer(1, 0.1 * inch))

    # Conclusion with summary points
    story.append(Paragraph("Conclusion", section_title_style))
    story.append(Paragraph(conclusion, text_style))
    
    # Add summary points
    summary_points = [fake.sentence() for _ in range(3)]
    story.append(Paragraph("Key Takeaways:", section_title_style))
    
    # Create numbered points using simple paragraphs
    for idx, point in enumerate(summary_points, 1):
        story.append(Paragraph(
            f"{idx}. {point}",
            ParagraphStyle(
                'numbered',
                parent=text_style,
                leftIndent=35,
                firstLineIndent=0,
                spaceBefore=5,
                spaceAfter=5,
                textColor=colors.HexColor('#2C3E50')
            )
        ))
    
    # Add a final relevant image
    final_image = get_random_image("success+achievement")
    if final_image:
        story.append(final_image)
        story.append(Paragraph("Figure 3: Visual Summary", subtitle_style))
    
    story.append(PageBreak())

    # References with enhanced formatting
    story.append(Paragraph("References", section_title_style))
    for ref in references:
        story.append(Paragraph(ref, reference_style))
    
    # Add a note about generated content
    story.append(Spacer(1, 0.3 * inch))
    story.append(Paragraph(
        "Note: This document was automatically generated with enhanced formatting and visual elements.",
        ParagraphStyle("Note", parent=styles["Normal"], fontSize=8, textColor=colors.gray)
    ))

    # Build the PDF
    doc.build(story)

    print(f"📄 Academic-style PDF created and saved as: {filename}")
