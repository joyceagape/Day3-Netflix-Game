# 🎬 Guess the Netflix Title

A trivia game built with Python, pandas and Streamlit using the Netflix Movies and TV Shows dataset.
Read a plot summary and pick the correct title from four options.

## Features
- Multiple-choice trivia from real Netflix plot descriptions
- Movie / TV Show filter
- Hints (country and director)
- Score tracking

## How to run

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m streamlit run app.py
```

The app downloads the dataset automatically if `data/netflix_titles.csv` is not present.