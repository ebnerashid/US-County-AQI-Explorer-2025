## US-County-AQI-Explorer-2025
County-level air quality analysis and predictive modeling across the contiguous United States
## Project Overview
This project investigates geographical variations in annual average Air Quality Index (AQI) and its relationships with population density, establishment density, and annual average temperature across the contiguous United States.
The project was developed as part of the CMSE 830 course at Michigan State University.

## Intended Users
Researchers, students, and individuals interested in exploring regional air quality conditions and associated factors.

## Research Question
To what extent can population density, establishment density, and annual average temperature explain and predict county-level annual average AQI?

## Data Sources (clickable links are included in the report)

U.S. EPA — Daily County AQI

U.S. Census Bureau — Population Estimates

U.S. Census Bureau — County Gazetteer Files

U.S. Bureau of Labor Statistics — QCEW

NOAA — Climate at a Glance

U.S. Census Bureau — Cartographic Boundary Files

Following data processing, integration and filtering, 774 counties with at least 300 days of AQI observations were retained for analysis.

## Analytical Methods

Data preparation and integration using county FIPS codes

Exploratory data analysis and geographical visualization

Pearson correlation analysis

Linear regression

Polynomial regression

Random forest regression

Model evaluation using an 80:20 training-testing split, R² and RMSE

## Streamlit Application

The interactive application allows users to explore county-level information, geographical distributions, statistical relationships, model performance, and annual average AQI estimates.

Live application: https://us-county-aqi-explorer-2025.streamlit.app/

## Installation and Run Instructions

Clone the repository:

git clone https://github.com/ebnerashid/US-County-AQI-Explorer-2025.git

Navigate to the project directory: `cd US-County-AQI-Explorer-2025`

Install the required dependencies: `pip install -r requirements.txt`

Run the application: `streamlit run app.py`

## Repository Contents

app.py — Streamlit application code

Model_US_AQI_Analysis_2025.ipynb — Analysis and predictive modeling notebook

US_Master_Dataset_2025.csv — Integrated master dataset

US_AQI_Analysis_Dataset_2025.csv — Filtered analytical dataset

US_AQI_Polynomial_Model_2025.pkl — Selected predictive model

US_Model_Comparison_2025.csv — Model evaluation results

requirements.txt — Application dependencies

PNG files — Analytical figures and geographical visualizations

Final_Project_Report.pdf — Final written report

AI_Use_Disclosure.pdf — Generative AI-use disclosure

## Limitations

The predictive models demonstrated limited predictive capability, with testing R² values below 0.10. The application is intended for exploratory purposes rather than reliable air quality forecasting or health-related decisions.

## References and Acknowledgements

The project uses publicly available datasets from the U.S. EPA, U.S. Census Bureau, BLS, and NOAA.

Python libraries used include Pandas, NumPy, Plotly, Scikit-learn, Joblib, and Streamlit. Additional references are provided in the final project report.

## AI Use Disclosure

AI Tool Used: ChatGPT (GPT-6).

Purpose of Use: AI was used to assist with Python coding, debugging, data processing assistance, Streamlit development assistance and improvements, and github documentation.

Representative Tasks: Data analysis and implementation and improvements of interactive application features.

Verification and Modification: The suggested code and outputs were tested and reviewed. Unnecessary analytical steps were excluded, and code and visualization features were modified according to project requirements.

My Contribution: I selected the research question and datasets, made methodological decisions, performed the analysis, interpreted the results, and finalized/wrote the project. 

## Author

Ebne Rashid
Michigan State University
CMSE 830 — Fall 2026
