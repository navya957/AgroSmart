
import streamlit as st
import sys
from pathlib import Path

# Add project directory to Python path
BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from src.recommend import recommend_crop
from src.crop_info import get_crop_info
from src.pdf_report import generate_pdf_report
import tempfile
import os

# Page configuration
st.set_page_config(
    page_title="AgroSmart",
    page_icon="🌱",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #f4f8f2;
}

.main-title {
    font-size: 42px;
    font-weight: bold;
    color: #176b36;
}

.subtitle {
    color: #55745d;
    font-size: 18px;
}

.crop-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #dce8d9;
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🌱 AgroSmart</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-Based Intelligent Crop Recommendation System'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# Sidebar
st.sidebar.title("🌾 AgroSmart Menu")

menu = st.sidebar.radio(
    "Navigation",
    ["Crop Recommendation", 
     "Prediction History", 
     "Crop Analytics", 
     "Model Performance",
     "About Project"
    ]
)
if menu == "Crop Recommendation":

    st.header("Enter Soil & Weather Details")

    st.write(
        "Provide your agricultural field parameters "
        "to receive suitable crop suggestions."
    )

    col1, col2 = st.columns(2)

    with col1:

        nitrogen = st.number_input(
            "Nitrogen (N)",
            min_value=0.0,
            max_value=200.0,
            value=90.0
        )

        phosphorus = st.number_input(
            "Phosphorus (P)",
            min_value=0.0,
            max_value=200.0,
            value=42.0
        )

        potassium = st.number_input(
            "Potassium (K)",
            min_value=0.0,
            max_value=250.0,
            value=43.0
        )

        temperature = st.number_input(
            "Temperature (°C)",
            min_value=0.0,
            max_value=60.0,
            value=20.8
        )

    with col2:

        humidity = st.number_input(
            "Humidity (%)",
            min_value=0.0,
            max_value=100.0,
            value=82.0
        )

        ph = st.number_input(
            "Soil pH",
            min_value=0.0,
            max_value=14.0,
            value=6.5
        )

        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            max_value=500.0,
            value=202.9
        )

    st.divider()

    if st.button(
        "🌱 Recommend Crops",
        type="primary",
        use_container_width=True
    ):

        try:

            results = recommend_crop(
                nitrogen,
                phosphorus,
                potassium,
                temperature,
                humidity,
                ph,
                rainfall
            )

            st.session_state["results"] = results
            if "history" not in st.session_state:
                st.session_state["history"] = []

            st.session_state["history"].append({
                "Nitrogen": nitrogen,
                "Phosphorus": phosphorus,
                "Potassium": potassium,
                "Temperature": temperature,
                "Humidity": humidity,
                "pH": ph,
                "Rainfall": rainfall,
                "Recommended Crop": results[0]["crop"],
                "Prediction Score": results[0]["confidence"]
            })

            st.success("Crop recommendations generated!")

        except Exception as e:

            st.error(f"Prediction error: {e}")

    # Display recommendations
    if "results" in st.session_state:

        results = st.session_state["results"]

        st.header("🌾 Recommended Crops")

        columns = st.columns(3)

        for i, result in enumerate(results):

            crop = result["crop"]
            confidence = result["confidence"]

            info = get_crop_info(crop)

            with columns[i]:

                st.markdown(
                    f'<div class="crop-card">'
                    f'<h3>{i+1}. {crop.title()}</h3>'
                    f'<p>Prediction score: {confidence}%</p>'
                    f'</div>',
                    unsafe_allow_html=True
                )

                st.progress(
                    min(confidence / 100, 1.0)
                )

                st.write("**Description**")
                st.write(info["description"])

                st.write("**Suitable Soil**")
                st.write(info["soil"])

                st.write("**Growing Season**")
                st.write(info["season"])

                st.write("**Water Requirement**")
                st.write(info["water"])

                st.write("**Cultivation Tips**")
                st.write(info["tips"])
                st.divider()

        st.subheader("📄 Download Crop Report")

        if st.button("Generate PDF Report"):

            soil_data = {
                "Nitrogen (N)": nitrogen,
                "Phosphorus (P)": phosphorus,
                "Potassium (K)": potassium,
                "Temperature": temperature,
                "Humidity": humidity,
                "Soil pH": ph,
                "Rainfall": rainfall
            }

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as temp_file:

                pdf_path = temp_file.name

            try:
                generate_pdf_report(
                    soil_data,
                    results,
                    pdf_path
                )

                with open(pdf_path, "rb") as pdf_file:
                    st.download_button(
                        "⬇️ Download AgroSmart PDF",
                        data=pdf_file,
                        file_name="AgroSmart_Crop_Report.pdf",
                        mime="application/pdf"
                    )

            except Exception as e:
                st.error(f"PDF generation error: {e}")

            finally:
                if os.path.exists(pdf_path):
                    os.remove(pdf_path)
elif menu == "Prediction History":

    st.header("📊 Prediction History")

    if "history" in st.session_state and st.session_state["history"]:

        import pandas as pd

        history_df = pd.DataFrame(st.session_state["history"])

        st.success(
            f"Total Predictions: {len(history_df)}"
        )

        st.dataframe(
            history_df,
            use_container_width=True
        )

        csv = history_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Prediction History",
            data=csv,
            file_name="agrosmart_history.csv",
            mime="text/csv"
        )

        if st.button("🗑️ Clear History"):
            st.session_state["history"] = []
            st.rerun()

    else:
        st.info("No prediction history available. Generate a crop recommendation first.")
elif menu == "Crop Analytics":

    import pandas as pd
    import plotly.express as px

    st.header("📊 AgroSmart Crop Analytics")

    # Load dataset
    DATA_PATH = BASE_DIR / "dataset" / "Crop_recommendation.csv"

    try:
        df = pd.read_csv(DATA_PATH)

        # Summary metrics
        col1, col2, col3 = st.columns(3)

        col1.metric("Total Records", len(df))
        col2.metric("Crop Varieties", df["label"].nunique())
        col3.metric("Average Temperature",
                    f"{df['temperature'].mean():.1f} °C")

        st.divider()

        # Crop distribution
        st.subheader("🌾 Crop Distribution")

        crop_counts = df["label"].value_counts().reset_index()
        crop_counts.columns = ["Crop", "Count"]

        fig1 = px.bar(
            crop_counts,
            x="Crop",
            y="Count",
            color="Count",
            title="Number of Records per Crop"
        )

        st.plotly_chart(fig1, use_container_width=True)

        # Soil nutrients
        st.subheader("🧪 Soil Nutrient Analysis")

        nutrient_data = df[["N", "P", "K"]].mean().reset_index()
        nutrient_data.columns = ["Nutrient", "Average Value"]

        fig2 = px.bar(
            nutrient_data,
            x="Nutrient",
            y="Average Value",
            title="Average Nitrogen, Phosphorus and Potassium"
        )

        st.plotly_chart(fig2, use_container_width=True)

        # Weather analysis
        st.subheader("🌦️ Weather Analysis")

        fig3 = px.scatter(
            df,
            x="temperature",
            y="rainfall",
            color="label",
            title="Temperature vs Rainfall by Crop",
            labels={
                "temperature": "Temperature (°C)",
                "rainfall": "Rainfall (mm)",
                "label": "Crop"
            }
        )

        st.plotly_chart(fig3, use_container_width=True)

    except Exception as e:
        st.error(f"Unable to load analytics: {e}")
elif menu == "Model Performance":

    import pandas as pd
    import plotly.express as px

    st.header("🧠 Deep Learning Model Performance")

    st.subheader("Model Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Test Accuracy", "97.95%")
    col2.metric("Algorithm", "ANN")
    col3.metric("Output Classes", "22 Crops")

    st.divider()

    # Training history
    HISTORY_PATH = BASE_DIR / "outputs" / "training_history.csv"

    if HISTORY_PATH.exists():

        history = pd.read_csv(HISTORY_PATH)

        st.subheader("📈 Training Accuracy")

        accuracy_columns = [
            col for col in history.columns
            if "accuracy" in col.lower()
        ]

        if accuracy_columns:
            fig = px.line(
                history,
                y=accuracy_columns,
                title="Training and Validation Accuracy"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("📉 Training Loss")

        loss_columns = [
            col for col in history.columns
            if "loss" in col.lower()
        ]

        if loss_columns:
            fig2 = px.line(
                history,
                y=loss_columns,
                title="Training and Validation Loss"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

elif menu == "Model Performance":

    import pandas as pd
    import plotly.express as px

    st.header("🧠 Deep Learning Model Performance")

    st.subheader("Model Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Test Accuracy", "97.95%")
    col2.metric("Algorithm", "ANN")
    col3.metric("Output Classes", "22 Crops")

    st.divider()

    # Training history
    HISTORY_PATH = BASE_DIR / "outputs" / "training_history.csv"

    if HISTORY_PATH.exists():

        history = pd.read_csv(HISTORY_PATH)

        st.subheader("📈 Training Accuracy")

        accuracy_columns = [
            col for col in history.columns
            if "accuracy" in col.lower()
        ]

        if accuracy_columns:
            fig = px.line(
                history,
                y=accuracy_columns,
                title="Training and Validation Accuracy"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("📉 Training Loss")

        loss_columns = [
            col for col in history.columns
            if "loss" in col.lower()
        ]

        if loss_columns:
            fig2 = px.line(
                history,
                y=loss_columns,
                title="Training and Validation Loss"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

    else:
        st.warning("Training history file not found.")

    # Confusion matrix
    MATRIX_PATH = BASE_DIR / "outputs" / "confusion_matrix.csv"

    if MATRIX_PATH.exists():

        matrix = pd.read_csv(MATRIX_PATH, index_col=0)

        st.subheader("🎯 Confusion Matrix")

        fig3 = px.imshow(
            matrix,
            text_auto=True,
            aspect="auto",
            color_continuous_scale="Greens",
            title="Actual vs Predicted Crops"
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

    else:
        st.warning("Confusion matrix file not found.")
elif menu == "About Project":

    st.header("About AgroSmart")

    st.write("""
    AgroSmart is a Deep Learning-based crop
    recommendation application.

    It uses soil nutrient values and environmental
    parameters to predict suitable crops.

    **Deep Learning Model:** Artificial Neural Network

    **Framework:** TensorFlow / Keras

    **Frontend:** Streamlit

    **Dataset:** Crop Recommendation Dataset
    """)

    st.info(
        "This application is an educational prototype "
        "and its recommendations should be verified "
        "with local agricultural experts."
    )

st.divider()

st.caption(
    "AgroSmart | Deep Learning Mini Project | 2026"
)
