import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

# ==================================================
# 1. Page configuration
# ==================================================

st.set_page_config(
    page_title="U.S. County Air Quality Explorer",
    page_icon="🌎",
    layout="wide"
)

# ==================================================
# 2. Load datasets and model
# ==================================================

@st.cache_data
def load_data():
    df = pd.read_csv(
        "US_Master_Dataset_2025.csv",
        dtype={"County_FIPS": str}
    )

    df_analysis = pd.read_csv(
        "US_AQI_Analysis_Dataset_2025.csv",
        dtype={"County_FIPS": str}
    )

    comparison = pd.read_csv(
        "US_Model_Comparison_2025.csv"
    )

    return df, df_analysis, comparison


df, df_analysis, comparison = load_data()


@st.cache_resource
def load_model():
    return joblib.load(
        "US_AQI_Polynomial_Model_2025.pkl"
    )


# ==================================================
# 3. Variable labels
# ==================================================

variable_labels = {
    "Average_AQI": "Annual Average AQI",
    "Population_Density": "Population Density (persons/km²)",
    "Establishment_Density": "Establishment Density (establishments/km²)",
    "Average_Temperature_F": "Annual Average Temperature (°F)"
}

# ==================================================
# 4. Sidebar navigation
# ==================================================

st.sidebar.title("🌎 AQI Explorer")

st.sidebar.markdown("**Contiguous United States — 2025**")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "County Explorer",
        "Statistical Analysis",
        "AQI Estimation"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("""
**CMSE 830 — Final Project**

Ebne Rashid

Michigan State University
""")

# ==================================================
# 5. Overview
# ==================================================

if page == "Overview":

    st.title("U.S. County Air Quality Explorer")
    st.subheader("Contiguous United States — 2025")

    st.markdown("""
    This project investigates county-level air quality
    and its relationships with population density,
    establishment density, and annual average temperature.
    """)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Counties", f"{len(df):,}")

    c2.metric(
        "Counties with AQI",
        f"{df['Average_AQI'].notna().sum():,}"
    )

    c3.metric(
        "Selected Counties",
        f"{len(df_analysis):,}"
    )

    c4.metric(
        "Mean Annual AQI",
        f"{df_analysis['Average_AQI'].mean():.2f}"
    )

    st.header("Project Objectives")

    st.markdown("""
    - Explore geographical variations in annual average AQI.
    - Investigate relationships between AQI and selected
      demographic, economic, and climatic variables.
    - Compare linear and nonlinear regression models.
    - Develop an interactive county-level air quality explorer.
    """)

    st.header("Geographical Distribution of AQI")

    st.image(
        "US_AQI_Map_2025.png",
        use_container_width=True
    )

    st.header("Methodology")

    st.markdown("""
    1. Collect and integrate county-level datasets.
    2. Conduct data cleaning and quality assessment.
    3. Select counties with at least 82% annual AQI coverage.
    4. Conduct exploratory and correlation analyses.
    5. Develop and compare regression models using an
       80:20 training-testing split.
    6. Develop an interactive Streamlit application.
    """)

    st.header("Data Sources")

    st.markdown("""
    | Dataset | Source |
    |---|---|
    | Daily AQI | [U.S. EPA AirData](https://aqs.epa.gov/aqsweb/airdata/download_files.html) |
    | County population | [U.S. Census Bureau](https://www.census.gov/programs-surveys/popest.html) |
    | County land area | [U.S. Census Gazetteer](https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html) |
    | Establishments | [BLS QCEW](https://www.bls.gov/cew/downloadable-data-files.htm) |
    | Average temperature | [NOAA Climate at a Glance](https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/county/mapping) |
    | County boundaries | [U.S. Census Bureau](https://www.census.gov/geographies/mapping-files/time-series/geo/cartographic-boundary.html) |
    """)

# ==================================================
# 6. County Explorer
# ==================================================

elif page == "County Explorer":

    st.title("County Air Quality Explorer")

    selected_variable = st.selectbox(
        "Select a variable",
        list(variable_labels.keys()),
        format_func=lambda x: variable_labels[x]
    )

    map_files = {
        "Average_AQI": "US_AQI_Map_2025.png",
        "Population_Density": "US_Population_Density_2025.png",
        "Establishment_Density": "US_Establishment_Density_2025.png",
        "Average_Temperature_F": "US_Temperature_2025.png"
    }

    st.image(
        map_files[selected_variable],
        use_container_width=True
    )

    st.header("Explore Individual Counties")

    c1, c2 = st.columns(2)

    selected_state = c1.selectbox(
        "Select State",
        sorted(df["State_Name"].dropna().unique())
    )

    state_data = df[
        df["State_Name"] == selected_state
    ]

    selected_county = c2.selectbox(
        "Select County",
        sorted(state_data["County_Name"].unique())
    )

    county = state_data[
        state_data["County_Name"] == selected_county
    ].iloc[0]

    st.subheader(f"{selected_county}, {selected_state}")

    def display_value(value, decimals=2):
        if pd.isna(value):
            return "Unavailable"
        return f"{value:,.{decimals}f}"

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Annual Average AQI",
        display_value(county["Average_AQI"])
    )

    c2.metric(
        "Population Density",
        display_value(county["Population_Density"])
    )

    c3.metric(
        "Establishment Density",
        display_value(county["Establishment_Density"])
    )

    c4.metric(
        "Temperature (°F)",
        display_value(county["Average_Temperature_F"])
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Population",
        display_value(county["Population"], 0)
    )

    c2.metric(
        "AQI Observation Days",
        display_value(county["AQI_Observation_Days"], 0)
    )

    c3.metric(
        "AQI Coverage",
        display_value(county["AQI_Coverage_Percent"]) + "%"
    )

    if county["AQI_Coverage_Percent"] < 82:
        st.warning(
            "This county does not meet the 82% AQI "
            "coverage requirement for statistical analysis."
        )

    st.header(f"County Comparison — {selected_state}")

    plot_data = state_data.dropna(
        subset=[selected_variable]
    ).sort_values(
        selected_variable,
        ascending=False
    )

    fig = px.bar(
        plot_data,
        x="County_Name",
        y=selected_variable,
        labels=variable_labels,
        color=selected_variable,
        color_continuous_scale="Viridis"
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="County",
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("County-Level Dataset")

    st.dataframe(
        state_data,
        use_container_width=True,
        hide_index=True
    )

# ==================================================
# 7. Statistical Analysis
# ==================================================

elif page == "Statistical Analysis":

    st.title("Statistical Analysis")

    st.info(
        f"Analysis includes {len(df_analysis)} counties "
        "with at least 82% annual AQI coverage."
    )

    tabs = st.tabs([
        "Descriptive Statistics",
        "Distributions",
        "Relationships",
        "Model Performance"
    ])

    with tabs[0]:

        st.subheader("Descriptive Statistics")

        st.dataframe(
            df_analysis[
                list(variable_labels.keys())
            ].describe().round(2).rename(
                columns=variable_labels
            ),
            use_container_width=True
        )

    with tabs[1]:

        st.subheader("Distribution of Variables")

        st.image(
            "US_Variable_Distributions_2025.png",
            use_container_width=True
        )

        st.subheader("Box Plots")

        st.image(
            "US_Variable_Boxplots_2025.png",
            use_container_width=True
        )

        st.markdown("""
        Population density and establishment density
        exhibit strongly right-skewed distributions.
        """)

    with tabs[2]:

        st.subheader("Relationships with AQI")

        predictor = st.selectbox(
            "Select independent variable",
            [
                "Population_Density",
                "Establishment_Density",
                "Average_Temperature_F"
            ],
            format_func=lambda x: variable_labels[x]
        )

        fig = px.scatter(
            df_analysis,
            x=predictor,
            y="Average_AQI",
            color="State_Name",
            hover_data=["County_Name", "State_Name"],
            labels=variable_labels,
            log_x=predictor in [
                "Population_Density",
                "Establishment_Density"
            ]
        )

        fig.update_layout(
            template="plotly_white",
            height=550
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Pearson Correlation Matrix")

        st.image(
            "US_Correlation_Matrix_2025.png",
            use_container_width=True
        )

        st.markdown("""
        - Temperature exhibits the strongest positive
          correlation with AQI among the selected variables.
        - Population density and establishment density
          are strongly correlated with each other.
        - All three variables show weak linear correlations
          with annual average AQI.
        """)

    with tabs[3]:

        st.subheader("Regression Model Comparison")

        st.dataframe(
            comparison.round(4),
            use_container_width=True,
            hide_index=True
        )

        st.image(
            "US_Model_Comparison_2025.png",
            use_container_width=True
        )

        st.image(
            "US_Actual_vs_Predicted_Model_Comparison_2025.png",
            use_container_width=True
        )

        st.subheader("Key Findings")

        st.markdown("""
        - Random Forest demonstrates substantial overfitting.
        - Polynomial regression provides comparable testing
          performance with less overfitting.
        - Nonlinear models provide only marginal improvements
          over linear regression.
        - All models demonstrate limited predictive capability.
        """)

# ==================================================
# 8. AQI Estimation
# ==================================================

elif page == "AQI Estimation":

    st.title("Annual AQI Estimation")

    st.markdown("""
    Estimate annual average AQI using the selected
    second-degree polynomial regression model.
    """)

    st.warning(
        "This model has limited predictive accuracy "
        "(Testing R² = 0.0786; RMSE = 8.83 AQI units). "
        "Results are intended for exploratory purposes only."
    )

    st.subheader("Enter Independent Variables")

    population_density = st.number_input(
        "Population Density (persons/km²)",
        min_value=float(df_analysis["Population_Density"].min()),
        max_value=float(df_analysis["Population_Density"].max()),
        value=float(df_analysis["Population_Density"].median()),
        step=1.0
    )

    establishment_density = st.number_input(
        "Establishment Density (establishments/km²)",
        min_value=float(df_analysis["Establishment_Density"].min()),
        max_value=float(df_analysis["Establishment_Density"].max()),
        value=float(df_analysis["Establishment_Density"].median()),
        step=0.1
    )

    temperature = st.slider(
        "Annual Average Temperature (°F)",
        min_value=float(df_analysis["Average_Temperature_F"].min()),
        max_value=float(df_analysis["Average_Temperature_F"].max()),
        value=float(df_analysis["Average_Temperature_F"].median()),
        step=0.1
    )

    if st.button("Estimate AQI", type="primary"):

        input_data = pd.DataFrame({
            "Population_Density": [population_density],
            "Establishment_Density": [establishment_density],
            "Average_Temperature_F": [temperature]
        })

        model = load_model()

        prediction = model.predict(input_data)[0]

        st.metric(
            "Estimated Annual Average AQI",
            f"{prediction:.2f}"
        )

        if prediction < 0 or prediction > 500:
            st.warning(
                "The estimate is outside the valid AQI range."
            )

        st.caption(
            "This is a statistical estimate of annual average "
            "AQI, not a daily AQI forecast or health advisory."
        )

    st.divider()

    st.subheader("Model Limitations")

    st.markdown("""
    - Limited number of independent variables.
    - Pollutant emissions are not explicitly considered.
    - Wind speed, precipitation, and wildfire activity
      are not included.
    - Low testing R² indicates weak predictive performance.
    - Model performance was evaluated using a single
      random training-testing split.
    """)

# ==================================================
# 9. Footer
# ==================================================

st.divider()

st.caption(
    "U.S. County Air Quality Explorer (2025) | "
    "CMSE 830 Final Project | Ebne Rashid | "
    "Michigan State University"
)
