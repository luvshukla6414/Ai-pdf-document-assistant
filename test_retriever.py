from backend.retriever import retrieve_chunks


question = "What is the main objective of this research paper?"

results = retrieve_chunks(question)

for i, chunk in enumerate(results, start=1):

    print(f"\n--- Result {i} ---")
    print("Page:", chunk["page"])
    print("Source:", chunk["source"])
    print("Content:", chunk["content"])