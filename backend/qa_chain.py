from langchain_google_genai import ChatGoogleGenerativeAI
from backend.retriever import retrieve_chunks


llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0
)


def generate_answer(question):

    retrieved_chunks = retrieve_chunks(question)

    context = ""

    for chunk in retrieved_chunks:

        context += f"""
        Source: {chunk['source']}
        Page: {chunk['page']}
        Content: {chunk['content']}
        """

    prompt = f"""
    You are an AI document assistant.

    Answer the user's question using only the provided context.

    If the answer is not available in the context,
    clearly say that the information is not available
    in the uploaded document.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = llm.invoke(prompt)

    return {
        "question": question,
        "answer": response.content,
        "sources": retrieved_chunks
    }