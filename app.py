import streamlit as st

st.set_page_config(page_title="Netflix Demo", layout="wide")

# Fake movie data
movies = [
    {
        "title": "The Silent Planet",
        "genre": "Sci-Fi",
        "description": "A mysterious world threatens a crew of explorers.",
        "image": "https://picsum.photos/300/450?random=1",
    },
    {
        "title": "Love in the Rain",
        "genre": "Romance",
        "description": "Two strangers meet in the middle of a storm.",
        "image": "https://picsum.photos/300/450?random=2",
    },
    {
        "title": "Dark Streets",
        "genre": "Action",
        "description": "A detective fights crime in a dangerous city.",
        "image": "https://picsum.photos/300/450?random=3",
    },
]

st.markdown(
    "<h1 style='text-align:center; color:#E50914;'>Netflix Demo</h1>",
    unsafe_allow_html=True,
)

# Sidebar search
st.sidebar.header("Search")
query = st.sidebar.text_input("Search movies")

# Filter movies
filtered = [m for m in movies if query.lower() in m["title"].lower()]

cols = st.columns(3)

# Movie cards
for i, movie in enumerate(filtered):
    with cols[i % 3]:
        st.image(movie["image"], use_column_width=True)
        st.subheader(movie["title"])
        st.caption(movie["genre"])

        if st.button(f"Details: {movie['title']}"):
            st.session_state["selected"] = movie

# Movie details page
if "selected" in st.session_state:
    movie = st.session_state["selected"]
    st.markdown("---")
    st.header(movie["title"])
    st.image(movie["image"], width=300)
    st.write(f"### Genre: {movie['genre']}")
    st.write(movie["description"])
