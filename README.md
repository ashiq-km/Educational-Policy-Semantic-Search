<img src = "https://media.istockphoto.com/id/93458915/photo/classical-head-on-open-book.jpg?s=612x612&w=0&k=20&c=0aKiW5oULsdMzxxcfTiYXFV8-TukdBv47qbAl56iilc="
  width = "100%"
  style="max-width: 100%; height: auto;"/>


# 📚 Educational Policy Semantic Search Engine

A semantic search system built to intelligently retrieve relevant sections from an educational policy document using modern NLP embeddings.

Instead of traditional keyword matching, this system understands **meaning and context** to return more accurate results.

---

## 🚀 Project Overview

This project implements:

- 🔎 Semantic search over an educational policy document
- 🧠 Context-aware text embeddings
- 📦 Vector storage for similarity search
- ⚡ Fast retrieval using cosine similarity

The system allows users to input natural language queries and retrieves the most relevant policy sections based on semantic similarity.

---

## 🏗️ Architecture

User Query
↓
Text Embedding Model
↓
Vector Representation
↓
Vector Store (Similarity Search)
↓
Top-K Relevant Policy Sections



---

## 🛠️ Tech Stack

- Python 🐍
- Sentence Embeddings
- FAISS (Vector Store)
- NumPy
- (Optional) Streamlit / CLI Interface

---

## 📂 Project Structure


```
project/
│
├── src/
│ ├── main.py
│ ├── embedding.py
│ ├── search.py
│
├── data/
│ └── educational_policy.txt
│
├── requirements.txt
├── README.md
└── .gitignore

```


---

## ⚙️ How It Works

### 1️⃣ Document Processing
- The educational policy document is split into smaller chunks.
- Each chunk is converted into a vector embedding.

### 2️⃣ Vector Storage
- All embeddings are stored in a vector database (FAISS).

### 3️⃣ Query Search
- User query is converted into an embedding.
- Similarity is computed against stored vectors.
- Top matching sections are returned.

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd <repo-name>
```

### 2. Create virtual environment

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate


### 3. Install dependencies

pip install -r requirements.txt


### 4. Run the application

python src/main.py

---

## 🧪 Example Query

What are the teacher qualification requirements?

🔎 Output:

Section X.X: Teacher eligibility criteria...

Section Y.Y: Professional training requirements...

---


## 🎯 Why Semantic Search?

Traditional search:

❌ Exact keyword match required

❌ Misses contextual meaning

Semantic search:

✅ Understands intent

✅ Retrieves meaning-based results

✅ Works even if wording is different


---

## 📈 Future Improvements

Add web interface (Streamlit / FastAPI)

Add hybrid search (keyword + semantic)

Improve chunking strategy

Deploy on cloud

Add reranking model


---


## 🤝 Contributing

Pull requests are welcome!
If you'd like to improve the system, feel free to fork and submit a PR.


---

## 📜 License

This project is for educational and research purposes.


---

## ⭐ Support

If you found this useful, consider giving this repo a star!


---

If you want, I can also:

- Make it more **corporate / production-ready**
- Make it more **minimal and clean**
- Or tailor it specifically for **job portfolio / recruiter impact**

Since you're building AI projects for interviews, I can optimize it to look more impressive technically.




