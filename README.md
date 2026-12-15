# Surface-roughness-prediction
Machine Learning-Based Surface Roughness Prediction in Turning Operations

## Project Overview
This project uses Machine Learning to predict surface roughness (Ra) in turning operations using machining parameters and experimental data from AISI 12L14 steel.

A Random Forest Regression model is used to study the relationship between machining conditions and surface roughness.

## Objectives
- Predict surface roughness (Ra) using machining parameters.
- Apply machine learning techniques to a mechanical engineering problem.
- Analyse the importance of different machining parameters.
- Evaluate model performance using regression metrics.

## Dataset
- **Material:** AISI 12L14 Steel
- **Source:** Zenodo
- **Dataset:** [Turning Operations Dataset](https://zenodo.org/records/23422177)

## Input Features
- Cutting Speed (Vc)
- Feed Rate (f)
- Depth of Cut (d)
- Tool/measurement category (ϕ)
- Tool Wear (VB)
- Position (P)
- Angular position (theta)

## Target Variable
- Surface Roughness (Ra)

## Methodology
1. Dataset collection
2. Data preprocessing and cleaning
3. Data merging and averaging of repeated measurements
4. Feature selection and encoding
5. Train-test splitting based on specimen groups
6. Random Forest Regression model training
7. Model evaluation and feature importance analysis

## Machine Learning Model
**Algorithm:** Random Forest Regressor

## Model Performance

| Evaluation Metric | Result |
|---|---:|
| MAE | 0.693 |
| RMSE | 1.292 |
| R² Score | 0.186 |

*Note: These are the results from the current prototype. The model has limited predictive performance and requires further improvement.*

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Google Colab

## Project Applications
- Understanding machining parameter relationships
- Preliminary surface roughness prediction
- Supporting machining process analysis

## Future Improvements
- Test additional machine learning algorithms.
- Improve model generalisation.
- Perform further feature engineering.
- Develop a web-based prediction interface using Flask or Streamlit.
- Deploy the application using Render.

## References
1. Dataset: [Zenodo – AISI 12L14 Steel Turning Dataset](https://zenodo.org/records/23422177)
2. Scikit-learn Documentation: https://scikit-learn.org/
3. Pandas Documentation: https://pandas.pydata.org/docs/

## Author
Mechanical Engineering Student

**Project Type:** Machine Learning + Mechanical Engineering
