
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

# Output PDF location
file_path = "data/banking_documents/personal_loan_policy.pdf"

# Create PDF document
pdf = SimpleDocTemplate(
    file_path,
    pagesize=A4
)

styles = getSampleStyleSheet()
content = []

# Document title
content.append(
    Paragraph("Personal Loan Policy", styles["Title"])
)
content.append(Spacer(1, 20))

# Sample policy content
sections = [
    ("1. Introduction",
     "This is a synthetic banking policy document created for "
     "our GenAI learning project. It does not represent an actual "
     "bank's approved lending policy."),

    ("2. Loan Eligibility",
     "Applicants must be at least 21 years old. Applicants must "
     "have a stable source of income and satisfy the bank's "
     "internal verification requirements."),

    ("3. Income Requirements",
     "For this sample policy, salaried applicants should have a "
     "minimum monthly income of Rs. 25,000. Self-employed applicants "
     "must provide evidence of a stable business income."),

    ("4. Required Documents",
     "Applicants should provide identity proof, address proof, "
     "recent salary slips, bank statements and employment details, "
     "where applicable."),

    ("5. Credit Assessment",
     "The bank reviews the applicant's credit history, existing "
     "financial obligations, repayment capacity and other relevant "
     "risk factors before making a lending decision."),

    ("6. Loan Approval",
     "Loan approval is subject to document verification, credit "
     "assessment and the bank's applicable internal approval process.")
]

# Add sections to PDF
for heading, text in sections:
    content.append(
        Paragraph(heading, styles["Heading2"])
    )

    content.append(
        Paragraph(text, styles["BodyText"])
    )

    content.append(Spacer(1, 15))

# Generate PDF
pdf.build(content)

print("Sample banking PDF created successfully!")
