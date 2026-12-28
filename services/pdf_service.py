import pymupdf


def extract_text_from_pdf(pdf_file):

    document = pymupdf.open(
        stream=pdf_file.read(),
        filetype="pdf"
    )

    extracted_text = ""

    try:
        for page in document:
            extracted_text += page.get_text()

    finally:
        document.close()

    return extracted_text