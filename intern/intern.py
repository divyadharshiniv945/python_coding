import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib import colors

# Read data from Excel file
try:
    df = pd.read_excel('student_scores.xlsx')
except Exception as e:
    print(f"Error reading Excel file: {e}")
    exit()

# Group data by student and calculate total and average scores
grouped = df.groupby('StudentID').agg({'Score': ['sum', 'mean']}).reset_index()
grouped.columns = ['StudentID', 'TotalScore', 'AverageScore']

# Merge with original data to get subject-wise scores
merged_df = pd.merge(df, grouped, on='StudentID')

# Function to generate PDF report card
def generate_report_card(student_id, student_name, total_score, average_score, subject_scores):
    pdf_file = f'report_card_{student_id}.pdf'
    doc = SimpleDocTemplate(pdf_file, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph(f'Report Card: {student_name}', styles['Title']))
    elements.append(Paragraph(f'Total Score: {total_score}', styles['Normal']))
    elements.append(Paragraph(f'Average Score: {average_score:.2f}', styles['Normal']))
    
    table_data = [['Subject', 'Score']] + subject_scores
    table = Table(table_data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    elements.append(table)
    doc.build(elements)

# Generate report cards for each student
for student_id in merged_df['StudentID'].unique():
    student_data = merged_df[merged_df['StudentID'] == student_id]
    student_name = student_data['StudentName'].iloc[0]
    total_score = student_data['TotalScore'].iloc[0]
    average_score = student_data['AverageScore'].iloc[0]
    subject_scores = list(zip(student_data['Subject'], student_data['Score']))
    
    generate_report_card(student_id, student_name, total_score, average_score, subject_scores)

print("Report cards generated successfully.")
