import numpy as np
import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="Microalgae Biomass Predictor",
    page_icon="🌱",
    layout="wide"
)

# Load saved model and features
model = joblib.load("microalgae_biomass_model.pkl")
features = joblib.load("model_features.pkl")

# Dashboard heading
st.title("🌱 Microalgae Biomass Prediction")
st.subheader("AI-Based Photobioreactor Prediction System")

st.write(
    "Enter the cultivation parameters below "
    "to estimate microalgae biomass concentration."
)

st.info(
    "This is an experimental prediction tool. "
    "Predictions are not validated operating recommendations."
)

# Input section
st.header("Cultivation Parameters")

col1, col2 = st.columns(2)

with col1:
    irradiance = st.number_input(
        "Irradiance",
        min_value=79.73,
        max_value=195.40,
        value=141.37
    )

    no3 = st.number_input(
        "NO3",
        min_value=23.25,
        max_value=244.54,
        value=74.01
    )

    temperature = st.number_input(
        "Temperature",
        min_value=20.92,
        max_value=23.89,
        value=22.24
    )

    ph = st.number_input(
        "pH",
        min_value=6.55,
        max_value=9.52,
        value=7.84
    )

with col2:
    o2_gas = st.number_input(
        "O2 Gas",
        min_value=9.21,
        max_value=9.58,
        value=9.35
    )

    co2_gas = st.number_input(
        "CO2 Gas",
        min_value=406.40,
        max_value=897.20,
        value=646.80
    )

    conductivity = st.number_input(
        "Conductivity",
        min_value=253.10,
        max_value=307.24,
        value=280.05
    )

# Prediction button
if st.button("Predict Biomass", type="primary"):

    input_data = pd.DataFrame(
        [[
            irradiance,
            no3,
            temperature,
            ph,
            o2_gas,
            co2_gas,
            conductivity
        ]],
        columns=features
    )

    prediction = model.predict(input_data)[0]

    st.divider()

    st.subheader("Prediction Result")

    st.metric(
        label="Predicted Biomass",
        value=f"{prediction:.3f} g/L"
    )

    if prediction < 0:
        st.warning(
            "The model returned a negative biomass estimate. "
            "This is physically invalid and indicates model limitations."
        )
    else:
        st.success("Prediction generated successfully.")

    st.caption(
        "Prediction is an estimate from a preliminary model, "
        "not a validated biological measurement."
    )


# Interactive Cultivation Analysis

st.divider()

st.header("Interactive Cultivation Analysis")

st.write(
    "Explore how predicted biomass changes when "
    "irradiance varies while other parameters remain constant."
)

# Create input data independently of the prediction button
base_input = pd.DataFrame(
    [[
        irradiance,
        no3,
        temperature,
        ph,
        o2_gas,
        co2_gas,
        conductivity
    ]],
    columns=features
)

# Generate 30 irradiance values
irradiance_values = np.linspace(79.73, 195.40, 30)

# Create scenario data
scenario_data = pd.DataFrame(
    [base_input.iloc[0].to_dict()] * len(irradiance_values)
)

scenario_data["Irradiance"] = irradiance_values

# Predict biomass
scenario_predictions = model.predict(scenario_data)

# Prepare chart data
scenario_chart = pd.DataFrame({
    "Irradiance": irradiance_values,
    "Predicted Biomass": scenario_predictions
})


# Check prediction values
st.subheader("Prediction Data Check")

st.dataframe(scenario_chart.head(10))

st.write(
    "Minimum predicted biomass:",
    scenario_chart["Predicted Biomass"].min()
)

st.write(
    "Maximum predicted biomass:",
    scenario_chart["Predicted Biomass"].max()
)

#------------------------------------------

# Model Performance Section

st.divider()

st.header("Model Performance")

st.write(
    "Evaluation metrics obtained from the model's test dataset."
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Mean Absolute Error (MAE)",
    "0.1290"
)

col2.metric(
    "Root Mean Squared Error (RMSE)",
    "0.1623"
)

col3.metric(
    "R² Score",
    "0.1659"
)

st.warning(
    "The model currently has limited predictive accuracy. "
    "These metrics should be interpreted as preliminary results."
)


# Display irradiance vs predicted biomass graph
st.subheader("Irradiance vs Predicted Biomass")

st.line_chart(
    scenario_chart,
    x="Irradiance",
    y="Predicted Biomass"
)

st.caption(
    "Predictions are experimental model estimates, "
    "not validated biological measurements."
)
