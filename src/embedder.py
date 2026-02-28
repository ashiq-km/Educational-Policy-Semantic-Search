"""
We will create this file for embedding purpose
"""


from sentence_transformers import SentenceTransformer
import numpy as np


### --- This loads a light-weight BERT-based model

class Embedder:
    def __init__(self, model_name = 'all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)

    def encode(self, texts):
        embedding = self.model.encode(texts, convert_to_numpy = True)
        return embedding


