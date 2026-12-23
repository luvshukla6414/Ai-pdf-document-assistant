from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text(extracted_data):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = []

    for page_data in extracted_data:

        text = page_data["content"]

        page_number = page_data["page"]

        page_chunks = splitter.split_text(text)

        for chunk in page_chunks:

            chunks.append({
                "page": page_number,
                "content": chunk
            })

    return chunks