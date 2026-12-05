# AI Study Assistant

A study-material helper MVP that turns pasted notes into an extractive summary, revision keywords, and practice prompts.

## Features
- Paste class notes or textbook excerpts.
- Generate an extractive summary using TF-IDF sentence scoring.
- Identify frequent revision keywords.
- Create fill-in-the-blank practice prompts from the supplied material.
- Keep generated content grounded in the text provided by the student.

## Tech stack
Python, Streamlit, scikit-learn.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Current scope and limitations
This is a lightweight NLP baseline, not a large language model tutor. Summaries and questions are extracted from the input text and may need editing. It does not verify facts against an external textbook.

## Roadmap
- Add PDF/DOCX uploads.
- Add topic-wise flashcards and spaced repetition.
- Add optional LLM explanations with source-grounding.
- Add tests and accessibility improvements.

## Study responsibly
Use the output as a revision aid, not a replacement for attending class, reading the original material, or checking important answers.
