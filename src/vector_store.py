"""

We will build our vector store here
"""


import faiss
import numpy as np 

class VectorStore:


    # --- We use IndexFlatL2 which is simple and accurate ---

    def __init__(self, dimension: int):
        self.index = faiss.IndexFlatL2(dimension)
        self.text_chunks: list[str] = []


    def add(self, embeddings, chunks):
        self.index.add(embeddings)
        self.text_chunks.extend(chunks)


    def search(self, query_embedding, top_k = 2):
        distances, indices = self.index.search(query_embedding, top_k)
        results = [self.text_chunks[i] for i in indices[0]]

        return results
    
    