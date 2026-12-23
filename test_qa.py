from backend.qa_chain import generate_answer


question = "What is the main objective of this research paper?"

result = generate_answer(question)

print("\nQuestion:")
print(result["question"])

print("\nAnswer:")
print(result["answer"])

print("\nSources:")

for source in result["sources"]:

    print(f"\nPage: {source['page']}")
    print(f"Source: {source['source']}")