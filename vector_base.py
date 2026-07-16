import faiss
import numpy as np

def create_faiss_index(embeddings):
    dimension = len(embeddings[0])  # size of vector
    index = faiss.IndexFlatL2(dimension)

    index.add(np.array(embeddings))
    return index

def search(index, query_embedding, k=5):
    distances, indices = index.search(np.array([query_embedding]), k)
    return indices[0]

if __name__ == "__main__":
    from loader import load_code_files
    from embedder import embed_code_chunks, load_model

    # Load files
    code_files = load_code_files()

    # Create embeddings
    embeddings = embed_code_chunks(code_files)

    # Create FAISS index
    index = create_faiss_index(embeddings)

    print("FAISS index created!")

    # Test search
    model = load_model()
    query = input("Ask something about code: ")
    query_embedding = model.encode([query])[0]

    results = search(index, query_embedding)

    print("\nTop matching files:")
    for i in results:
        print(code_files[i][0])