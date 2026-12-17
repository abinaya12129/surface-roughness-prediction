# Machine Learning-Based Surface Roughness Prediction in Turning Operations

**A Mechanical Engineering and Machine Learning Project**

## Project Overview

This project presents a Machine Learning-based approach for predicting surface roughness (Ra) in turning operations using experimental machining data from AISI 12L14 steel.

The main objective is to explore how machining parameters influence surface quality and develop a predictive model that estimates surface roughness from the selected input parameters.

The project uses a Random Forest Regression algorithm and includes a complete workflow involving dataset preprocessing, repeated measurement averaging, categorical feature encoding, specimen-based train-test splitting, and model evaluation.

To demonstrate practical implementation, the trained model is integrated into an interactive Streamlit web application. Users can enter machining parameters and obtain an estimated surface roughness value through the application.

This project demonstrates the integration of Mechanical Engineering principles, data analysis, and Machine Learning for preliminary machining quality prediction.

## Project Objectives

- Develop a Machine Learning model to estimate surface roughness in turning operations.
- Analyse the relationship between machining parameters and surface quality.
- Perform data preprocessing and feature engineering.
- Evaluate model performance using regression metrics.
- Develop an interactive web application for model-based prediction.

## Dataset Description

- **Material:** AISI 12L14 Steel
- **Dataset Source:** Zenodo
- **Dataset Link:** https://zenodo.org/records/23422177
- **Original Measurements:** 2,448
- **Processed Measurements:** 816

The dataset contains experimental measurements collected under different turning conditions.

## Input Parameters

| Parameter | Description |
|---|---|
| Vc | Cutting Speed |
| f | Feed Rate |
| d | Depth of Cut |
| ϕ | Tool/Measurement Category |
| VB | Tool Wear |
| P | Measurement Position |
| theta | Angular Position |

## Target Variable

**Ra – Arithmetic Average Surface Roughness**

Ra represents the average deviation of a measured surface profile from its mean line.

## Project Methodology

1. **Dataset Collection:** Obtained experimental turning data from Zenodo.
2. **Data Preprocessing:** Cleaned and organised the machining measurements.
3. **Data Integration:** Combined measurement data with corresponding specimen and location information.
4. **Measurement Averaging:** Averaged repeated measurements to obtain 816 processed observations.
5. **Feature Engineering:** Selected input parameters and encoded categorical variables.
6. **Model Development:** Developed a Random Forest Regression model.
7. **Model Evaluation:** Used specimen-based train-test splitting and evaluated predictions using MAE, RMSE, and R².
8. **Web Integration:** Integrated the trained model into a Streamlit application and deployed it using Render.

## Machine Learning Algorithm

**Random Forest Regression**

Random Forest is an ensemble learning algorithm that combines multiple decision trees to generate predictions for regression problems.

It was selected to model the relationship between machining conditions and surface roughness.

## Model Performance

The model was evaluated using the following regression metrics:

| Evaluation Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 0.693 |
| Root Mean Squared Error (RMSE) | 1.292 |
| R² Score | 0.186 |

**Performance Note:** The current model demonstrates limited predictive performance. Further model optimisation, feature engineering, and validation are required to improve its generalisation capability.

## Feature Importance Analysis

Feature importance analysis was performed to examine the relative contribution of the input features to the Random Forest model's predictions.

The analysis helps identify which selected parameters are more influential within the trained model. These importance values represent model-based associations and should not be interpreted as proof of physical causation.

## Web Application

The trained model is integrated into an interactive Streamlit web application.

**Application Features:**
- Enter machining parameters through an interactive interface.
- Generate estimated surface roughness (Ra) values.
- View prediction results instantly.
- Access the application through a web browser.

**Live Demo:** [Open Surface Roughness Prediction App](YOUR_RENDER_URL)

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit
- Matplotlib
- Google Colab
- GitHub
- Render

## Project Applications

- Preliminary surface roughness estimation.
- Machining parameter analysis.
- Understanding machining quality prediction using Machine Learning.
- Demonstrating the integration of AI techniques in Mechanical Engineering.

## Future Improvements

- Improve prediction performance through hyperparameter optimisation.
- Compare Random Forest with other regression algorithms.
- Explore additional machining parameters and features.
- Evaluate model performance using larger and more diverse datasets.
- Improve model generalisation and reliability.

## References

1. **Dataset:** Zenodo – AISI 12L14 Steel Turning Dataset. https://zenodo.org/records/23422177
2. **Scikit-learn Documentation:** https://scikit-learn.org/
3. **Pandas Documentation:** https://pandas.pydata.org/docs/
4. **Streamlit Documentation:** https://docs.streamlit.io/

---

**Project Domain:** Mechanical Engineering | Machine Learning | Manufacturing Technology
