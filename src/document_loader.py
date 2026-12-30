
from pypdf import PdfReader

def load_pdf(file_path):

    # Open the PDF
    reader = PdfReader(file_path)

    extracted_text = ""

    # Read each page
    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text:
            extracted_text += text + "\n"

        print(f"Processed page: {page_number}")

    return extracted_text


if __name__ == "__main__":

    pdf_path = "data/banking_documents/personal_loan_policy.pdf"

    text = load_pdf(pdf_path)

    print("\n========== EXTRACTED PDF CONTENT ==========\n")

    print(text)

    print("\n===========================================")
