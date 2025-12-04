import pandas as pd

def load_documents_from_csv(csv_path):
    # Try different encodings (CSV files can be tricky)
    encodings_to_try = ["utf-8", "latin1", "ISO-8859-1", "cp1252"]

    df = None
    for enc in encodings_to_try:
        try:
            df = pd.read_csv(csv_path, encoding=enc)
            print(f"Loaded CSV successfully using encoding: {enc}")
            break
        except Exception as e:
            print(f"Failed with encoding {enc}: {e}")

    if df is None:
        print("Error: Could not read the CSV with any encoding.")
        return [], []

    # Possible text columns
    possible_columns = ["text", "article", "content", "body", "Text", "Article", "Content", "Body"]

    text_column = None
    for col in possible_columns:
        if col in df.columns:
            text_column = col
            break

    if text_column is None:
        print("Error: No text column found!")
        print("Your CSV columns:", df.columns.tolist())
        return [], []

    # Extract text column
    docs = df[text_column].astype(str).tolist()
    ids = df.index.tolist()

    return docs, ids

# --- TEST LOADING ---
docs, ids = load_documents_from_csv("Data/Articles.csv")

print("\nLoaded", len(docs), "documents.")

print("\nPreview of first 3 documents:")
for i in range(min(3, len(docs))):
    print(f"Doc {ids[i]}:", docs[i][:150], "...")
    
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import string

# Download required NLTK data (runs once)
nltk.download("punkt")
nltk.download("punkt_tab") 
nltk.download("stopwords")

stop_words = set(stopwords.words("english"))

def preprocess(text):
    # lowercase
    text = text.lower()

    # tokenize into words
    tokens = word_tokenize(text)

    # remove punctuation + stopwords
    cleaned = [
        word for word in tokens
        if word not in string.punctuation and word not in stop_words
    ]

    return cleaned

# --- PREPROCESS ALL DOCS ---
tokenized_docs = [preprocess(doc) for doc in docs]

print("\nPreprocessed", len(tokenized_docs), "documents.")
print("Example tokens from first document:", tokenized_docs[0][:20])
from rank_bm25 import BM25Okapi

# --- BUILD BM25 INDEX ---
bm25 = BM25Okapi(tokenized_docs)

print("\nBM25 index built successfully!")
def search(query, top_n=5):
    query_tokens = preprocess(query)
    scores = bm25.get_scores(query_tokens)

    # Get top N results
    top_indexes = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )[:top_n]

    print("\nSearch results:")
    for idx in top_indexes:
        print(f"Document {idx} (score: {scores[idx]:.4f})")
        print(docs[idx][:200], "...")   # show first 200 chars
        print("-" * 60)
while True:
    q = input("\nEnter your search query (or 'exit' to quit): ")
    if q.lower() == "exit":
        break
    search(q)