from loader import load_code_files
from embedder import embed_code_chunks, load_model
from vector_base import create_faiss_index, search

from transformers import pipeline

# Load everything once
print("Loading code files...")
code_files = load_code_files()

print("Creating embeddings...")
embeddings = embed_code_chunks(code_files)

print("Building search index...")
index = create_faiss_index(embeddings)

print("Loading LLM...")
qa_pipeline = pipeline("text-generation", model="gpt2")


def get_relevant_code(query):
    model = load_model()
    query_embedding = model.encode([query])[0]

    indices = search(index, query_embedding)

    results = []
    for i in indices:
        file_name, code = code_files[i]
        results.append(f"File: {file_name}\n{code[:1000]}")  # limit size

    return "\n\n".join(results)


while True:
    query = input("\nAsk about the code (or type 'exit'): ")

    if query.lower() == "exit":
        break

    context = get_relevant_code(query)

    prompt = f"""
You are a code assistant.

Here is relevant code:
{context}

Answer the question:
{query}
"""

    response = qa_pipeline(prompt, max_length=300, do_sample=True)

    print("\n🤖 Answer:\n")
    print(response[0]["generated_text"])