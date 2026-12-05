import re

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer

st.set_page_config(page_title="AI Study Assistant", page_icon="📚", layout="wide")

def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if len(s.strip()) > 25]

def summarize(text, count=5):
    sentences = split_sentences(text)
    if not sentences:
        return []
    if len(sentences) <= count:
        return sentences
    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform(sentences)
        weights = matrix.sum(axis=1).A1
        chosen = sorted(weights.argsort()[-count:])
        return [sentences[i] for i in chosen]
    except ValueError:
        # Fallback for text containing no usable terms after tokenization.
        return sentences[:count]

def keywords(text, limit=12):
    try:
        vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=100)
        matrix = vectorizer.fit_transform([text])
        terms = vectorizer.get_feature_names_out()
        scores = matrix.toarray()[0]
        order = scores.argsort()[::-1]
        return [terms[i] for i in order[:limit] if scores[i] > 0]
    except ValueError:
        return []

def make_questions(text, limit=8):
    sentences = split_sentences(text)
    questions = []
    for sentence in sentences:
        words = re.findall(r"\b[A-Za-z][A-Za-z0-9_-]{5,}\b", sentence)
        if not words:
            continue
        answer = max(words, key=len)
        prompt = re.sub(r"\b" + re.escape(answer) + r"\b", "________", sentence, count=1)
        questions.append((prompt, answer))
        if len(questions) >= limit:
            break
    return questions

st.title("📚 AI Study Assistant")
st.caption("Turn your notes into a quick revision sheet and practice prompts.")
notes = st.text_area("Paste your study material", height=300, placeholder="Paste your notes here...")

if st.button("Create revision pack", type="primary", disabled=len(notes.strip()) < 80):
    summary = summarize(notes)
    terms = keywords(notes)
    questions = make_questions(notes)

    st.subheader("Quick summary")
    if summary:
        for sentence in summary:
            st.markdown(f"- {sentence}")
    else:
        st.write("Not enough sentence-like text to summarize.")

    st.subheader("Revision keywords")
    st.write(" · ".join(terms) if terms else "No clear keywords detected.")

    st.subheader("Practice: fill in the blanks")
    if questions:
        for i, (prompt, answer) in enumerate(questions, 1):
            with st.expander(f"Question {i}: {prompt}"):
                st.write(f"Answer: **{answer}**")
    else:
        st.write("No suitable practice prompts could be extracted. Try adding more complete notes.")

    st.caption("This tool extracts and ranks content from your notes. Verify the summary and answers against your original material.")
else:
    st.caption("Add at least 80 characters of notes to generate a revision pack.")
