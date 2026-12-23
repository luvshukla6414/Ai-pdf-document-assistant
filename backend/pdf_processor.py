from pypdf import PdfReader

def extract_text(file_path):

    reader = PdfReader(file_path)

    extracted_data = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text:
            extracted_data.append({
                "page": page_number,
                "content": text
            })

    return extracted_data