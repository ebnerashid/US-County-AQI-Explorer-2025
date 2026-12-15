## US-County-AQI-Explorer-2025
County-level air quality analysis and predictive modeling across the contiguous United States
## Project Overview
This project investigates geographical variations in annual average Air Quality Index (AQI) and its relationships with population density, establishment density, and annual average temperature across the contiguous United States.
The project was developed as part of the CMSE 830 course at Michigan State University.

## Intended Users
Researchers, students, and individuals interested in exploring regional air quality conditions and associated factors.

## Research Question
To what extent can population density, establishment density, and annual average temperature explain and predict county-level annual average AQI?

## Data Sources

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
