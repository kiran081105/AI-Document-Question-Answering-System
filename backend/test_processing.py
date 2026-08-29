from app.services.pdf_service import extract_text_from_pdf
from app.services.chunk_service import create_chunks


file_path = "uploads/trail_2.pdf"

pages, page_count = extract_text_from_pdf(file_path)

print("Pages:", page_count)

chunks = create_chunks(pages)

print("Chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0]["text"])

print("\nPage:")
print(chunks[0]["page_number"])