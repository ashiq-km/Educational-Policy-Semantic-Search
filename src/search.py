"""
We will create a search pipeline here

"""

def semantic_search(query, embedder, vector_store, top_k = 3):

    query_embedding = embedder.encode([query])

    results = vector_store.search(query_embedding, top_k = top_k)

    return results

