
import streamlit as st
import pandas as pd
import joblib

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Greenhouse AI System",
    page_icon="🌱",
    layout="wide"
)

# --------------------------------
# LOAD MODEL AND DATA
# --------------------------------

@st.cache_resource
def load_model():
    return joblib.load("greenhouse_model.pkl")


@st.cache_data
def load_data():
    data = pd.read_excel("data/greenhouse.xlsx")

    data["Timestamp"] = pd.to_datetime(
        data["Date"].astype(str) + " " + data["Time"].astype(str)
    )

    return data.sort_values("Timestamp")


model = load_model()
df = load_data()

# --------------------------------
# SIDEBAR NAVIGATION
# --------------------------------

st.sidebar.title("🌱 Greenhouse AI")
st.sidebar.caption("Management System")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Temperature Prediction",
        "Analytics",
        "Model Information"
    ]
)

st.sidebar.divider()
st.sidebar.caption("AI-powered greenhouse monitoring")

# Latest historical observation, not a live sensor reading
latest = df.iloc[-1]

# --------------------------------
# OVERVIEW PAGE
# --------------------------------

if page == "Overview":

    st.title("Greenhouse Overview")
    st.write("Monitor environmental conditions and explore greenhouse data.")

    st.info(
        "Displaying the latest recorded observation in the historical dataset. "
        "This is not a live sensor feed."
    )

    st.subheader("Latest Recorded Conditions")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Internal Temperature", f"{latest['Tin1']:.1f} °C")
    col2.metric("Outside Temperature", f"{latest['Tout']:.1f} °C")
    col3.metric("Internal Humidity", f"{latest['Hin1']:.1f}%")
    col4.metric("Wind Measurement", f"{latest['Wv']:.2f}")

    st.divider()

    st.subheader("Temperature Trends")

    st.line_chart(
        df,
        x="Timestamp",
        y=["Tin1", "Tin2", "Tout"],
        x_label="Time",
        y_label="Temperature (°C)"
    )

    st.caption("Historical temperature measurements from the supplied dataset.")

# --------------------------------
# TEMPERATURE PREDICTION PAGE
# --------------------------------

elif page == "Temperature Prediction":

    st.title("Temperature Prediction")
    st.write("Predict internal greenhouse temperature 10 minutes ahead.")

    st.subheader("Enter Environmental Readings")

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:
            tin1 = st.number_input(
                "Internal Temperature (°C)",
                value=28.0
            )

            tout = st.number_input(
                "Outside Temperature (°C)",
                value=24.0
            )

            hin1 = st.number_input(
                "Internal Humidity",
                value=55.0
            )

        with col2:
            irr = st.number_input(
                "Irrigation Measurement",
                value=0.5
            )

            wv = st.number_input(
                "Wind Measurement",
                value=1.2
            )

        submitted = st.form_submit_button(
            "Predict Temperature",
            type="primary"
        )

    if submitted:

        input_data = pd.DataFrame([{
            "Tin1": tin1,
            "Tout": tout,
            "Hin1": hin1,
            "Irr": irr,
            "Wv": wv
        }])

        prediction = model.predict(input_data)[0]

        st.divider()
        st.subheader("Prediction Results")

        col1, col2 = st.columns(2)

        col1.metric(
            "Current Internal Temperature",
            f"{tin1:.2f} °C"
        )

        col2.metric(
            "Predicted Temperature",
            f"{prediction:.2f} °C",
            help="Estimated internal temperature 10 minutes ahead."
        )

        st.subheader("Management Recommendation")

        if prediction < 30:
            st.success(
                "NORMAL: Continue monitoring greenhouse conditions."
            )

        elif prediction < 35:
            st.warning(
                "WARNING: Temperature is rising. Monitor conditions."
            )

        else:
            st.error(
                "ALERT: High temperature. Cooling or ventilation is recommended."
            )

        st.caption(
            "The alert thresholds are provisional demonstration values."
        )

# --------------------------------
# ANALYTICS PAGE
# --------------------------------

elif page == "Analytics":

    st.title("Greenhouse Analytics")
    st.write("Explore historical environmental measurements.")

    st.subheader("Temperature Analysis")

    st.line_chart(
        df,
        x="Timestamp",
        y=["Tin1", "Tin2", "Tout"],
        x_label="Time",
        y_label="Temperature (°C)"
    )

    st.subheader("Humidity Analysis")

    st.line_chart(
        df,
        x="Timestamp",
        y=["Hin1", "Hin2", "Hout"],
        x_label="Time",
        y_label="Humidity (%)"
    )

    st.subheader("Irrigation Measurements")

    st.line_chart(
        df,
        x="Timestamp",
        y="Irr",
        x_label="Time",
        y_label="Recorded Irrigation Measurement"
    )

    st.caption(
        "These charts display historical dataset measurements, not live readings."
    )

# --------------------------------
# MODEL INFORMATION PAGE
# --------------------------------

elif page == "Model Information":

    st.title("Machine Learning Model")
    st.write("Performance information for the greenhouse temperature predictor.")

    st.subheader("Model Details")

    st.write("**Algorithm:** Linear Regression")
    st.write("**Prediction target:** Internal temperature (Tin1)")
    st.write("**Forecast horizon:** 10 minutes ahead")

    st.divider()

    st.subheader("Model Evaluation")

    col1, col2, col3 = st.columns(3)

    col1.metric("Mean Absolute Error", "0.4377 °C")
    col2.metric("Root Mean Squared Error", "0.6412 °C")
    col3.metric("R² Score", "0.9945")

    st.divider()

    st.subheader("Model Interpretation")

    st.write(
        "The model achieved an MAE of 0.4377 °C on the held-out test data. "
        "Its R² score was 0.9945."
    )

    st.warning(
        "The model was developed using five days of historical greenhouse "
        "data from Biskra, Algeria. Its performance has not been established "
        "for other greenhouse environments."
    )
