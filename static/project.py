from docx import Document

# Create the document
doc = Document()
doc.add_heading('AI-Powered Career Path Recommender System for Computer Science Students of Kano State Polytechnic', 0)
doc.add_paragraph('Prepared By: [Your Name]')
doc.add_paragraph('Department: Computer Science')
doc.add_paragraph('Institution: Kano State Polytechnic')
doc.add_paragraph('Supervisor: [Supervisor Name]')
doc.add_paragraph('Date: August 2025')
doc.add_page_break()

# Add chapters with placeholder content
chapters = {
    "Chapter 1: Introduction": 3,
    "Chapter 2: Literature Review": 5,
    "Chapter 3: System Analysis and Design": 6,
    "Chapter 4: Implementation": 7,
    "Chapter 5: Testing and Evaluation": 4,
    "Chapter 6: Deployment and Maintenance": 3,
    "Chapter 7: Conclusion and Recommendations": 3,
    "References": 1
}

for title, para_count in chapters.items():
    doc.add_heading(title, level=1)
    for _ in range(para_count):
        doc.add_paragraph(
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Quisque non erat mi. Etiam"
            " porta sem malesuada magna mollis euismod. Nulla vitae elit libero, a pharetra augue."
            " Curabitur blandit tempus porttitor. Integer posuere erat a ante venenatis dapibus posuere velit aliquet."
        )
    doc.add_page_break()

# Save the document
file_path = "/mnt/data/Career_Recommender_Report.docx"
doc.save(file_path)

file_path
