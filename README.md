# News Keyword Extractor (TF-IDF style)

Given multiple short documents (e.g. news snippets), compute simple term frequencies and extract top keywords per document.

## Features
- Load multiple text files from a folder
- Build simple term frequency stats
- Print top N keywords for each file

## Tech
- Python 3
- `scikit-learn` (for TfidfVectorizer) or a simple fallback

## How to Run
```bash
pip install -r requirements.txt
python main.py --folder samples --top 5
```

## Ideas to Improve
- Add stopword list
- Save results to CSV
- Wrap in a small FastAPI API
