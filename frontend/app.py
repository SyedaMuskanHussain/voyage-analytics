import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Voyage Analytics",
    page_icon="✈️",
    layout="wide"
)

# Main heading
st.title("✈️ Voyage Analytics")

st.subheader("Travel Data Analytics and Machine Learning Platform")

st.write(
    "Welcome to Voyage Analytics! "
    "Explore travel data, predict flight prices, "
    "and discover hotel recommendations."
)

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a Section",
    [
        "Home",
        "Flight Analytics",
        "Hotel Analytics",
        "User Analytics"
    ]
)

# Display selected page
if page == "Home":

    st.header("Welcome to Voyage Analytics")

    st.info(
        "Your platform for intelligent travel analytics "
        "and machine learning."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Travel Modules", "3")
    col2.metric("ML Applications", "3")
    col3.metric("Platform", "MLOps")

elif page == "Flight Analytics":

    st.header("Flight Analytics")
    st.write("Explore flight information and price predictions.")

elif page == "Hotel Analytics":

    st.header("Hotel Analytics")
    st.write("Explore hotel information and recommendations.")

elif page == "User Analytics":

    st.header("User Analytics")
    st.write("Explore user information and demographics.")