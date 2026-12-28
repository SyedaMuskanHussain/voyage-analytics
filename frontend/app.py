import streamlit as st
import requests

# Page Configuration
st.set_page_config(
    page_title="Voyage Analytics",
    page_icon="✈️",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .stApp {
        background-color: #f5f7fb;
    }

    .main-title {
        color: #173b65;
        font-size: 36px;
        font-weight: bold;
    }

    .welcome-box {
        background-color: #173b65;
        padding: 25px;
        border-radius: 12px;
        color: white;
        margin-bottom: 20px;
    }

    .welcome-box h2 {
        color: white;
    }

    .metric-box {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        border: 1px solid #e0e6ef;
    }

    .metric-box h2 {
        color: #173b65;
    }

    .module-box {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e0e6ef;
        min-height: 130px;
    }
</style>
""", unsafe_allow_html=True)


# Sidebar Navigation
st.sidebar.title("✈️ Voyage Analytics")
st.sidebar.write("Travel Intelligence Platform")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Flight Analytics",
        "Hotel Analytics",
        "User Analytics"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Voyage Analytics | MLOps Project")


# DASHBOARD PAGE
if page == "Dashboard":

    st.markdown(
        '<p class="main-title">Voyage Analytics</p>',
        unsafe_allow_html=True
    )

    # Welcome Banner
    st.markdown("""
    <div class="welcome-box">
        <h2>Welcome to Voyage Analytics!</h2>
        <p>
        Your intelligent travel analytics and machine learning platform.
        Explore flight prices, hotel recommendations and user insights.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # FASTAPI BACKEND CONNECTION
    st.subheader("Backend Connection")

    try:
        response = requests.get(
            "http://127.0.0.1:8000/app-info",
            timeout=5
        )

        if response.status_code == 200:

            data = response.json()

            st.success("FastAPI Backend Connected Successfully!")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.write("**Application Name**")
                st.write(data["name"])

            with col2:
                st.write("**Version**")
                st.write(data["version"])

            with col3:
                st.write("**Backend Status**")
                st.write(data["status"])

        else:
            st.error("Backend connection failed.")

    except requests.exceptions.RequestException:
        st.error("FastAPI backend is not running.")


    st.markdown("---")

    # Dashboard Metrics
    st.subheader("Platform Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="metric-box">
            <h2>3</h2>
            <p>Travel Datasets</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-box">
            <h2>3</h2>
            <p>ML Applications</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-box">
            <h2>MLOps</h2>
            <p>Platform</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Main Modules
    st.subheader("Platform Modules")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="module-box">
            <h3>✈️ Flight Analytics</h3>
            <p>Explore flight information and price analysis.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="module-box">
            <h3>🏨 Hotel Analytics</h3>
            <p>Explore hotel information and recommendations.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="module-box">
            <h3>👤 User Analytics</h3>
            <p>Understand user information and travel patterns.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("About the Project")

    st.write("""
    Voyage Analytics is a travel intelligence platform that combines
    data analytics, machine learning and MLOps technologies.

    The platform aims to provide flight price predictions,
    hotel recommendations and user analytics.
    """)


# FLIGHT ANALYTICS PAGE
elif page == "Flight Analytics":

    st.title("✈️ Flight Analytics")

    st.write("""
    This section will contain flight dataset analysis
    and machine learning-based flight price predictions.
    """)


# HOTEL ANALYTICS PAGE
elif page == "Hotel Analytics":

    st.title("🏨 Hotel Analytics")

    st.write("""
    This section will contain hotel dataset analysis
    and hotel recommendation features.
    """)


# USER ANALYTICS PAGE
elif page == "User Analytics":

    st.title("👤 User Analytics")

    st.write("""
    This section will contain user dataset analysis
    and user classification features.
    """)