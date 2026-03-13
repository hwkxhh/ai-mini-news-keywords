import argparse
from pathlib import Path

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
except ImportError:
    TfidfVectorizer = None


def load_documents(folder: Path):
    docs = []
    paths = []
    for p in sorted(folder.glob("*.txt")):
        docs.append(p.read_text(encoding="utf-8", errors="ignore"))
        paths.append(p)
    return docs, paths


def extract_keywords_sklearn(docs, top_n):
    vectorizer = TfidfVectorizer(max_features=5000)
    tfidf = vectorizer.fit_transform(docs)
    feature_names = vectorizer.get_feature_names_out()

    results = []
    for doc_idx in range(tfidf.shape[0]):
        row = tfidf[doc_idx].toarray().flatten()
        indices = row.argsort()[::-1][:top_n]
        keywords = [(feature_names[i], row[i]) for i in indices]
        results.append(keywords)
    return results


def main():
    parser = argparse.ArgumentParser(description="News keyword extractor")
    parser.add_argument("--folder", type=str, required=True, help="Folder with .txt files")
    parser.add_argument("--top", type=int, default=5, help="Top N keywords per file")
    args = parser.parse_args()

    folder = Path(args.folder)
    if not folder.exists() or not folder.is_dir():
        print(f"Folder not found: {folder}")
        return

    docs, paths = load_documents(folder)
    if not docs:
        print("No .txt files found in folder.")
        return

    if TfidfVectorizer is None:
        print("scikit-learn not installed. Install it or implement a simple TF-IDF fallback.")
        return

    all_keywords = extract_keywords_sklearn(docs, args.top)

    for path, kw in zip(paths, all_keywords):
        print(f"\n=== {path.name} ===")
        for word, score in kw:
            print(f"{word}: {score:.4f}")


if __name__ == "__main__":
    main()
