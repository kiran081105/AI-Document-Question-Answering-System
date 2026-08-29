import pymupdf 


def extract_text_from_pdf(file_path):

    document = pymupdf.open(
        file_path
    )

    pages = []

    for page_number, page in enumerate(
        document,
        start=1
    ):

        text = page.get_text(
            "text"
        )

        pages.append({
            "page_number": page_number,
            "text": text
        })

    page_count = len(pages)

    document.close()

    return pages, page_count