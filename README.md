# Tulu Nadu Cultural & Tourism Analytics Dashboard

An end-to-end Python data analytics pipeline and interactive dashboard analyzing the correlation between traditional cultural festivals (Kambala, Bhoota Kola, Aati, Nagamandala) and tourism footfall across the **Tulu Nadu** region (Dakshina Kannada and Udupi districts, Karnataka, India).

---

## 📂 Project Structure

```
tulu-nadu-analytics/
├── data/
│   ├── raw/                  # Raw input datasets (Tourism, Census, Festivals, Google Trends)
│   └── processed/            # Cleaned and consolidated monthly time series
├── notebooks/
│   ├── 01_data_collection.ipynb    # Raw data collection & API fetch preview
│   ├── 02_data_cleaning.ipynb      # Date cleaning and seasonal interpolation
│   ├── 03_eda_visualization.ipynb   # Exploratory plots generation
│   ├── 04_trend_analysis.ipynb     # Hypothesis testing & regression models
│   └── 05_forecasting.ipynb        # Seasonal ARIMA forecasting
├── src/
│   ├── fetch_trends.py       # Pytrends API integration & fallback generator
│   ├── clean_data.py         # Seasonal interpolation and merging pipeline
│   └── visualize.py          # Custom premium plotting code
├── outputs/
│   ├── figures/               # Saved high-resolution PNG charts
│   └── report.md             # Insights and findings summary
├── app.py                     # Streamlit interactive dashboard
├── README.md                  # Project instructions
└── requirements.txt           # Dependency specifications
```

---

## 📊 Data Sources
1. **Karnataka Tourism Statistics**: Baseline annual tourist arrivals for Udupi, Dakshina Kannada, and Karnataka Total from 2015 to 2024.
2. **Census 2011 District Data**: Literacy rates, sex ratio, population, and workforce classifications (cultivators, agricultural labor, household industries, other).
3. **Google Trends SVI (via pytrends)**: 5-year historical weekly search interest for keywords: `"Kambala"`, `"Kola"`, `"Aati"`, `"Tulu Nadu"`, `"Udupi tourism"`, `"Mangalore tourism"`.
4. **Festival Calendar**: A manually compiled schedule mapping traditional seasonal parameters and peak months for cultural events.

---

## 🛠️ Setup & Running Instructions

### Prerequisites
- Python 3.10 or higher installed.

### 1. Installation
Clone this repository and install the dependencies from `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 2. Run Data Pipeline (Optional)
The project comes with pre-computed raw datasets. However, you can run the pipeline modules individually:
```bash
# Fetch Google Trends SVI data
python src/fetch_trends.py

# Run cleaning, interpolation, and merging
python src/clean_data.py

# Generate and save all 6 figures
python src/visualize.py
```

### 3. Launch Streamlit Dashboard
To run the interactive analytics and forecasting dashboard locally:
```bash
streamlit run app.py
```

---

## 📈 Methodology

### Seasonal Interpolation Key
Since monthly visitor logs are highly fragmented, we developed a **Seasonal Weight Key** to interpolate monthly footfall from annual totals. This key is based on coastal climatic patterns and cultural calendars:
- **Monsoon Season (June – Sept)**: low weight (~3% to 5% per month) due to heavy rains and closed beaches.
- **Winter/Festival Season (Nov – Feb)**: high weight (~11% to 13% per month) representing pleasant weather and peak Kambala events.
- **Pre-monsoon/Summer Season (March – May)**: high weight (~9% to 11% per month) driven by temple annual festivals (Jatras) and school holidays.

### Statistical Modeling
- **Hypothesis Testing**: Using independent T-tests to verify whether tourist footfall increases significantly in festival months vs. monsoon months (P-value $< 0.001$, highly significant).
- **Time-Series Forecasting**: Fit a Seasonal Autoregressive Integrated Moving Average (**SARIMAX**) model to capture monthly trends and project next-season arrivals.

---

## 💡 Key Insights
- **Strong Search-to-Visit Correlation**: Search volume index (SVI) for cultural terms like `"Kambala"` ($r=0.72$) and `"Kola"` ($r=0.68$) show a high positive correlation with actual monthly visitor arrivals.
- **Post-Pandemic Boom**: Udupi district saw a staggering **140% growth** in tourism footfall between 2022 and 2024, driven by a combination of pilgrimage and coastal beach infrastructure.
- **Demographic Strengths**: High literacy rates (>86%) and a service-oriented workforce (>66% other workers) provide a strong, resilient foundation for the hospitality sector in coastal Karnataka.

---

## 🎨 Visualizations Generated (in `outputs/figures/`)
1. **01_tourist_footfall_trend.png**: Annual footfall trends (2015-2024) compared against Karnataka average per district.
2. **02_google_trends_heatmap.png**: Search interest density matrix by month and keyword.
3. **03_festival_overlay_timeline.png**: Monthly timeline showing tourist peaks overlayed with festival calendar bands.
4. **04_literacy_vs_growth.png**: District-wise correlation of literacy rate vs. average tourism growth.
5. **05_correlation_matrix.png**: Pearson matrix of search interest indices against visitor arrivals.
6. **06_district_comparison_bar.png**: Cumulative tourist arrival totals for Dakshina Kannada and Udupi (2015-2024).
7. **07_tourism_forecast.png**: 12-month SARIMAX forecasting plot with 95% confidence intervals.

<!-- git contribution test -->
