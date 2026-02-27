import os
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

BASE_PATH = os.path.dirname(os.path.abspath(__file__))

def load_knowledge(domain):
    file_path = os.path.join(BASE_PATH, "knowledge_base", f"{domain}.txt")

    if not os.path.exists(file_path):
        return ["No domain knowledge found."]

    with open(file_path, "r", encoding="utf-8") as f:
        return f.readlines()

def retrieve_context(query, domain):
    knowledge = load_knowledge(domain)

    knowledge_embeddings = model.encode(knowledge)
    query_embedding = model.encode([query])

    scores = np.dot(knowledge_embeddings, query_embedding.T).flatten()
    top_index = np.argmax(scores)

    return knowledge[top_index]