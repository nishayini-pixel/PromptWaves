
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="PromptWaves | AI Research Desk",
    page_icon="📊",
    layout="wide"
)

st.title("PromptWaves")
st.subheader("Autonomous Multi-Agent AI Research Desk")

st.info(
    "Development version: Awaiting the official "
    "hackathon dataset and AI agent integration."
)

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Data Explorer",
        "AI Research",
        "Portfolio",
        "Security & Verification"
    ]
)

if page == "Dashboard":

    st.header("Research Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Companies Analysed", "—")
    col2.metric("Forecasts Generated", "—")
    col3.metric("Verified Reports", "—")

    st.divider()

    st.subheader("System Status")

    st.write("Dataset: Awaiting official data")
    st.write("AI Agents: Under development")
    st.write("Security Verification: Under development")
    st.write("Portfolio Engine: Under development")

    st.warning(
        "No predictions are available yet. "
        "Connect the official dataset and agent modules first."
    )

elif page == "Data Explorer":

    st.header("Dataset Explorer")

    uploaded_file = st.file_uploader(
        "Upload official hackathon CSV dataset",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.success("CSV uploaded successfully!")

            st.write("Dataset dimensions:", df.shape)

            st.subheader("Dataset Preview")
            st.dataframe(df.head(10), use_container_width=True)

            st.subheader("Available Columns")
            st.write(list(df.columns))

        except Exception as error:
            st.error(f"Could not read CSV: {error}")

    else:
        st.info("Upload the official dataset to begin analysis.")

elif page == "AI Research":

    st.header("Multi-Agent Research")

    st.write("Bullish Analyst: Under development")
    st.write("Bearish Analyst: Under development")
    st.write("Neutral Analyst: Under development")
    st.write("Judge Agent: Under development")

    st.info("Research reports will appear here after integration.")

elif page == "Portfolio":

    st.header("Simulated Portfolio")

    st.info(
        "Portfolio simulation will be enabled "
        "after the forecasting engine is implemented."
    )

elif page == "Security & Verification":

    st.header("Security and Evidence Verification")

    st.write("Citation Validation: Pending")
    st.write("Manipulation Detection: Pending")
    st.write("Prompt Injection Detection: Pending")

    st.info("Verification reports will appear here after integration.")
