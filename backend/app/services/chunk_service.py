def create_chunks(
    pages,
    chunk_size=800,
    overlap=150
):

    chunks = []

    for page in pages:

        page_number = page["page_number"]
        text = page["text"]

        # Clean whitespace

        text = " ".join(
            text.split()
        ).strip()

        if not text:
            continue

        start = 0
        chunk_index = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[
                start:end
            ].strip()

            if chunk_text:

                chunks.append({
                    "page_number": page_number,
                    "chunk_index": chunk_index,
                    "text": chunk_text
                })

                chunk_index += 1

            # Move forward while keeping overlap

            next_start = end - overlap

            if next_start <= start:
                break

            start = next_start

    return chunks