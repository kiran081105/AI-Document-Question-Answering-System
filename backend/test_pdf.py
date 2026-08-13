from app.services.pdf_service import extract_text_from_pdf

pdf_path = "uploads/trail.pdf"

pages = extract_text_from_pdf(pdf_path)

for page in pages:
    print(f"\n--- Page {page['page_number']} ---")
    print(page["text"][:500])