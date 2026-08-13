from app.services.pdf_service import extract_text_from_pdf
from app.services.chunk_service import create_chunks


pdf_path = "uploads/410bd13c-d7b9-4375-9f44-9c1221685ada.pdf"

pages = extract_text_from_pdf(pdf_path)

chunks = create_chunks(pages)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks[:5]):
    print(f"\n--- Chunk {i + 1} ---")
    print("Page:", chunk["page_number"])
    print(chunk["text"])