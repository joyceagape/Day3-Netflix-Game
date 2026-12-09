import random
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Guess the Netflix Title", page_icon="🎬")

DATA_PATH = "data/netflix_titles.csv"
DATA_URL = "https://huggingface.co/datasets/harshi321/netflix-movies_shows/resolve/main/netflix_titles.csv"


@st.cache_data
def load():
    try:
        d = pd.read_csv(DATA_PATH)
    except FileNotFoundError:
        d = pd.read_csv(DATA_URL)
    return d.dropna(subset=["title", "description", "release_year", "listed_in"])


df = load()


def new_question():
    choice = st.session_state.get("type_choice", "All")
    pool = df if choice == "All" else df[df.type == choice]
    answer = pool.sample(1).iloc[0]
    wrong = pool[pool.title != answer.title].sample(3).title.tolist()
    options = wrong + [answer.title]
    random.shuffle(options)
    st.session_state.q = (answer, options)
    st.session_state.answered = False


# Sidebar filter: must be outside new_question() so it renders on every run
st.sidebar.selectbox(
    "Content type",
    ["All", "Movie", "TV Show"],
    key="type_choice",
    on_change=new_question,
)

if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.total = 0
    new_question()

answer, options = st.session_state.q

st.title("🎬 Guess the Netflix Title")
st.caption(f"Score: {st.session_state.score}/{st.session_state.total}")

st.write(f"**{answer.type}** | {answer.release_year} | {answer.listed_in}")
st.write(answer.description)

with st.expander("Need a hint?"):
    st.write(f"Country: {answer.country if pd.notna(answer.country) else 'Unknown'}")
    st.write(f"Director: {answer.director if pd.notna(answer.director) else 'Unknown'}")

choice = st.radio("Which title is it?", options, index=None)

if st.button("Submit") and choice and not st.session_state.answered:
    st.session_state.answered = True
    st.session_state.total += 1
    if choice == answer.title:
        st.session_state.score += 1
        st.success("Correct!")
    else:
        st.error(f"Wrong. It was: {answer.title}")

st.button("Next question", on_click=new_question)