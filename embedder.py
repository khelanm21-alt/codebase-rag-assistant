from sentence_transformers import SentenceTransformer

def load_model():
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return model

def embed_code_chunks(code_chunks):
    model = load_model()
    texts = [chunk[1] for chunk in code_chunks]  # only code
    embeddings = model.encode(texts)
    return embeddings

if __name__ == "__main__":
    from loader import load_code_files

    code_files = load_code_files()
    embeddings = embed_code_chunks(code_files)

    print(f"Created {len(embeddings)} embeddings")