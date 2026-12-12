import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
from pathlib import Path

# PAGE CONFIG
st.set_page_config(
    page_title="GRID-SAGE",
    page_icon="⚡",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"
MODEL_PATH = BASE_DIR / "models" / "grid_fault_model.pkl"

# DESIGN
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080d20, #151331, #10253b);
    color: white;
}
h1, h2, h3 {
    color: #66e3ff !important;
}
[data-testid="stMetric"] {
    background: rgba(255,255,255,0.07);
    padding: 18px;
    border-radius: 15px;
    border: 1px solid rgba(102,227,255,0.3);
}
.stButton button {
    background: linear-gradient(90deg, #6c63ff, #00c9ff);
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)


# LOAD DATA
@st.cache_data
def load_data():
    files = {
        "bus": "bus_results.csv",
        "line": "line_results.csv",
        "fault": "fault_report.csv",
        "prediction": "ai_prediction_report.csv"
    }

    data = {}

    for key, filename in files.items():
        path = DATA_DIR / filename

        if not path.exists():
            return None

        data[key] = pd.read_csv(path)

    return data


@st.cache_resource
def load_model():
    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)
    return None


data = load_data()
model = load_model()

# HEADER
st.title("⚡ GRID-SAGE")
st.subheader("AI-Powered Smart Grid Digital Twin")
st.caption("Intelligent Grid Monitoring | Fault Detection | AI Predictions")

st.markdown("---")

if data is None:
    st.error("Required project data files are missing.")
    st.stop()

# SIDEBAR
st.sidebar.title("⚡ GRID-SAGE")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Voltage Monitoring",
        "Line Monitoring",
        "Fault Detection",
        "AI Predictions",
        "Interactive Simulation",
        "AI Explainability"
    ]
)


# OVERVIEW
if page == "Overview":

    st.header("Grid Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Buses", len(data["bus"]))
    col2.metric("Total Lines", len(data["line"]))
    col3.metric(
        "AI Model",
        "Available" if model else "Not Found"
    )

    st.success("Grid simulation data loaded successfully.")

    st.info(
        "GRID-SAGE monitors a simulated electrical grid "
        "and identifies abnormal operating conditions."
    )


# VOLTAGE MONITORING
elif page == "Voltage Monitoring":

    st.header("Voltage Monitoring")

    bus_df = data["bus"]

    st.dataframe(bus_df, width="stretch")

    voltage_col = next(
        (c for c in bus_df.columns
         if c.lower() in ["vm_pu", "voltage", "voltage_pu"]),
        None
    )

    if voltage_col:

        fig = px.bar(
            bus_df,
            x=bus_df.index,
            y=voltage_col,
            title="Bus Voltage Levels"
        )

        fig.add_hline(y=0.95, line_dash="dash")
        fig.add_hline(y=1.05, line_dash="dash")

        st.plotly_chart(fig, width="stretch")


# LINE MONITORING
elif page == "Line Monitoring":

    st.header("Transmission Line Monitoring")

    line_df = data["line"]

    st.dataframe(line_df, width="stretch")

    loading_col = next(
        (c for c in line_df.columns
         if c.lower() in
         ["loading_percent", "loading", "line_loading"]),
        None
    )

    if loading_col:

        fig = px.bar(
            line_df,
            x=line_df.index,
            y=loading_col,
            title="Transmission Line Loading"
        )

        fig.add_hline(y=100, line_dash="dash")

        st.plotly_chart(fig, width="stretch")


# FAULT DETECTION
elif page == "Fault Detection":

    st.header("Electrical Fault Detection")

    st.dataframe(data["fault"], width="stretch")

    st.success("Fault detection analysis completed.")


# AI PREDICTIONS
elif page == "AI Predictions":

    st.header("AI Fault Predictions")

    prediction_df = data["prediction"]

    st.dataframe(prediction_df, width="stretch")

    prediction_col = next(
        (c for c in prediction_df.columns
         if "prediction" in c.lower()),
        None
    )

    if prediction_col:

        counts = prediction_df[prediction_col].value_counts()

        fig = px.pie(
            values=counts.values,
            names=counts.index,
            title="AI Prediction Distribution"
        )

        st.plotly_chart(fig, width="stretch")


# INTERACTIVE SIMULATION
elif page == "Interactive Simulation":

    st.header("🧪 Interactive Fault Simulation")

    if model is None:
        st.error("AI model not found. Train the model first.")
        st.stop()

    col1, col2 = st.columns(2)

    with col1:
        voltage = st.slider(
            "Bus Voltage (pu)",
            0.80, 1.20, 1.02, 0.01
        )

    with col2:
        loading = st.slider(
            "Line Loading (%)",
            0.0, 150.0, 25.0, 1.0
        )

    if st.button("⚡ ANALYSE GRID CONDITION"):

        input_data = pd.DataFrame(
            [[voltage, loading]],
            columns=["voltage", "line_loading"]
        )

        prediction = model.predict(input_data)[0]

        if prediction == "NORMAL":
            st.success("GRID CONDITION: NORMAL")

        elif prediction == "UNDER_VOLTAGE":
            st.warning("GRID CONDITION: UNDER VOLTAGE")

        elif prediction == "OVER_VOLTAGE":
            st.warning("GRID CONDITION: OVER VOLTAGE")

        elif prediction == "OVERLOAD":
            st.error("GRID CONDITION: LINE OVERLOAD")

        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(input_data)[0]
            confidence = max(probabilities) * 100

            st.metric(
                "Model Prediction Confidence",
                f"{confidence:.2f}%"
            )

        st.caption(
            "Educational simulation using synthetic training data. "
            "Not connected to a real electrical grid."
        )


# AI EXPLAINABILITY
elif page == "AI Explainability":

    st.header("🤖 AI Explainability")

    st.write(
        "This page explains which input features influence "
        "the Random Forest model's predictions."
    )

    importance_path = DATA_DIR / "feature_importance.csv"
    graph_path = DATA_DIR / "feature_importance.png"

    if importance_path.exists():

        importance_df = pd.read_csv(importance_path)

        st.subheader("Feature Importance Scores")

        st.dataframe(importance_df, width="stretch")

        fig = px.bar(
            importance_df,
            x="Feature",
            y="Importance",
            title="AI Feature Importance",
            text_auto=".3f"
        )

        st.plotly_chart(fig, width="stretch")

        st.subheader("Explanation")

        for _, row in importance_df.iterrows():

            st.write(
                f"**{row['Feature']}** contributes "
                f"{row['Importance'] * 100:.2f}% "
                f"to the model's feature importance."
            )

    else:
        st.warning(
            "Feature importance file not found. "
            "Run python models\\fault_classifier.py first."
        )

    st.info(
        "Feature importance measures how much the trained model "
        "relies on each input feature. It does not prove causation."
    )


# FOOTER
st.markdown("---")

st.markdown(
    "<center>GRID-SAGE | Smart Grid Intelligence System</center>",
    unsafe_allow_html=True
)