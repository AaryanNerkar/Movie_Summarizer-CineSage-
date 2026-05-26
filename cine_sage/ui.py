import streamlit as st
from cine_sage.core import analyze_movie

st.set_page_config(
    page_title="CineSage",
    page_icon="🎬",
    layout="centered"
)

st.markdown("""
<style>
.main {
    padding-top: 2rem;
}

.stTextArea textarea {
    border-radius: 15px;
}

.result-box {
    background: #f8f9fa;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #e6e6e6;
    margin-top: 20px;
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 30px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">🎬 CineSage</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Extract Movie Information Instantly</div>',
    unsafe_allow_html=True
)

paragraph = st.text_area(
    "Movie Description",
    height=250,
    placeholder="Paste a detailed movie description here..."
)

analyze = st.button(
    "Analyze Movie",
    use_container_width=True
)

if analyze:
    if not paragraph:
        st.warning("Please paste a movie description before clicking Analyze Movie.")
    else:
        with st.spinner("Analyzing movie description..."):
            try:
                result = analyze_movie(paragraph)
            except Exception as error:
                st.error("Movie analysis failed. Check your API key, .env settings, and network connection.")
                st.write(str(error))
            else:
                st.markdown('<div class="result-box">', unsafe_allow_html=True)

                st.subheader("Movie Name")
                st.write(result.movie_name or "(Not found)")

                st.subheader("Actors")
                if result.actors:
                    for actor in result.actors:
                        st.write(f"• {actor}")
                else:
                    st.write("No actors detected.")

                st.subheader("Genres")
                if result.genres:
                    for genre in result.genres:
                        st.write(f"• {genre}")
                else:
                    st.write("No genres detected.")

                st.subheader("Story Summary")
                st.write(result.story_summary or "(No summary generated)")

                st.markdown('</div>', unsafe_allow_html=True)
