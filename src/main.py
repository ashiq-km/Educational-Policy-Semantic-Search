from pdf_loader import load_pdf
from chunker import chunk_text
from embedder import Embedder
from vector_store import VectorStore
from search import semantic_search
from llm import GroqLLM



llm = GroqLLM()

def main():


    import os

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    pdf_path = os.path.join(BASE_DIR, "data", "beat_policy.pdf")
    # --- Load PDF ---

    text = load_pdf(pdf_path)

    # --- chunk ---

    chunks = chunk_text(text)

    ## --- Initialize embedder ---

    embedder = Embedder()


    # --- Create Embeddings ---

    embeddings = embedder.encode(chunks)


    # --- Build FAISS Index ---

    dimension = embeddings.shape[1]
    vector_store = VectorStore(dimension)

    vector_store.add(embeddings, chunks)


    print("Semantic Search Ready 🚀")


    while True:
        query = input("\nHow may I assist you?!\n")

        if query.lower() == "exit":
            break

        results = semantic_search(query, embedder, vector_store)

        context = "\n\n".join(results)

        answer = llm.generate(query,context)


        print("\nAnswer:\n")
        print(answer)
        print("-"*100)
        # print("\nTop Results: \n")

        # for i, j in enumerate(results, start = 1):
        #     print(f"{i}. {j}")
        #     print("*"*100)




if __name__ == "__main__":
    main()

