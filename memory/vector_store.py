
from sentence_transformers import SentenceTransformer
import faiss

model = SentenceTransformer('all-MiniLM-L6-v2')
index = faiss.IndexFlatL2(384)
memory = []

def add_memory(text):
    vec = model.encode([text])
    index.add(vec)
    memory.append(text)

def search_memory(query):
    vec = model.encode([query])
    D, I = index.search(vec, 3)
    return [memory[i] for i in I[0] if i < len(memory)]
