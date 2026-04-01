import chromadb
from sentence_transformers import SentenceTransformer
import ollama

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Connect to vector DB
client = chromadb.PersistentClient(path="db")
collection = client.get_collection("reviews")

def ask_question(question):
    # Convert question to embedding
    q_embedding = model.encode(question).tolist()

    # Retrieve similar reviews
    results = collection.query(
        query_embeddings=[q_embedding],
        n_results=3
    )

    reviews = results['documents'][0]
    context = "\n".join(reviews)

    # Prompt for LLM
    prompt = f"""
    You are a product review assistant.
    Based on the following customer reviews:
    {context}

    Answer this question:
    {question}
    """

    # Ask local LLM
    response = ollama.chat(
        model='llama3',
        messages=[{'role': 'user', 'content': prompt}]
    )

    return response['message']['content']


if __name__ == "__main__":
    question = input("Ask a question: ")
    answer = ask_question(question)

    print("\nAI Answer:\n")
    print(answer)