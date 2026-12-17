# AI-Based Photobioreactor Biomass Prediction System

## Project Overview

This project focuses on developing a machine learning-based system to estimate microalgae biomass concentration using photobioreactor cultivation parameters.

The system uses cultivation data from *Verrucodesmus verrucosus* and applies different regression algorithms to study the relationship between process parameters and biomass concentration.

An interactive Streamlit dashboard allows users to enter cultivation parameters, obtain biomass estimates, and explore how predicted biomass changes with irradiance.

## Objectives

- Analyze photobioreactor cultivation data.
- Study the relationship between process parameters and microalgae biomass.
- Develop machine learning models for biomass estimation.
- Compare different regression algorithms.
- Build an interactive dashboard for cultivation analysis.

## Dataset Description

The dataset contains 1,080 observations and 11 columns.

**Input parameters:**
- Irradiance
- NO3
- Temperature
- pH
- O2 Gas
- CO2 Gas
- Conductivity

**Target variable:**
- Biomass (g/L)

The dataset also includes optical density (OD), row number, and cultivation section information.

Note: The dataset contains interpolated observations. These observations should not be interpreted as independent experimental runs.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## Machine Learning Models

The following regression models were evaluated:

1. Linear Regression
2. Polynomial Regression
3. Random Forest Regression
4. Baseline Regression

Model performance was assessed using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

The preliminary Linear Regression model achieved:

| Metric | Result |
|---|---:|
| MAE | 0.1290 |
| RMSE | 0.1623 |
| R² Score | 0.1659 |

These results represent the evaluated test split and should not be interpreted as evidence of validated industrial prediction performance.

## Interactive Streamlit Dashboard

The dashboard provides:

- User input for cultivation parameters.
- Biomass prediction.
- Interactive irradiance scenario analysis.
- Predicted biomass visualization.

## Project Structure

```text
AI-Photobioreactor-Prediction/
│
├── app.py
├── microalgae_biomass_model.pkl
├── model_features.pkl
├── requirements.txt
└── README.md
```

## How to Run the Project

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd AI-Photobioreactor-Prediction
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application:

```bash
streamlit run app.py
```

## Limitations

- The dataset contains interpolated observations.
- Model performance is preliminary.
- Predictions are estimates and are not experimentally validated.
- The application is intended for educational and research exploration, not direct industrial process control.

## Future Scope

- Incorporating additional experimental cultivation datasets.
- Exploring time-series modelling techniques.
- Improving model interpretability.
- Integrating real-time photobioreactor sensor data.
- Developing advanced process monitoring and optimization capabilities.

## Author

B.Tech Biotechnology Project

**Project Title:** AI-Based Photobioreactor Biomass Prediction System

**Domain:** Biotechnology | Machine Learning | Bioprocess Engineering

