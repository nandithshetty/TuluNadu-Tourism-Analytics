import os
import json

def create_notebook(filename, cells):
    """
    Creates a Jupyter notebook (.ipynb) with the given filename and cells.
    """
    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "name": "python"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }
    
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(notebook, f, indent=2)
    print(f"Created notebook: {filename}")

def main():
    # 1. 01_data_collection.ipynb
    cells_01 = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# 01. Data Collection\n",
                "\n",
                "This notebook documents the data collection process for the **Tulu Nadu Cultural & Tourism Analytics Dashboard** project. \n",
                "We collect:\n",
                "1. **Karnataka Tourism Statistics** (Baseline yearly arrivals)\n",
                "2. **Census 2011 District Data** (Dakshina Kannada and Udupi demographics)\n",
                "3. **Google Trends Search Volume Index (SVI)** using the `pytrends` library (covering: Kambala, Kola, Aati, Tulu Nadu, Udupi tourism, Mangalore tourism)\n",
                "4. **Manually curated Festival Calendar**"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import pandas as pd\n",
                "import sys\n",
                "sys.path.append('..')\n",
                "\n",
                "# Run the fetch trends script\n",
                "from src.fetch_trends import main as run_fetch_trends\n",
                "run_fetch_trends()"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Load and preview raw files\n",
                "print(\"=== Tourism Statistics Yearly Baseline ===\")\n",
                "df_tourism = pd.read_csv('../data/raw/karnataka_tourism_raw.csv')\n",
                "display(df_tourism.head(10))\n",
                "\n",
                "print(\"\\n=== Census 2011 Data ===\")\n",
                "df_census = pd.read_csv('../data/raw/census_2011_raw.csv')\n",
                "display(df_census)\n",
                "\n",
                "print(\"\\n=== Google Trends Raw Data ===\")\n",
                "df_trends = pd.read_csv('../data/raw/google_trends_raw.csv')\n",
                "display(df_trends.head(10))"
            ]
        }
    ]
    create_notebook('notebooks/01_data_collection.ipynb', cells_01)

    # 2. 02_data_cleaning.ipynb
    cells_02 = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# 02. Data Cleaning & Integration\n",
                "\n",
                "This notebook handles the cleaning, time-series interpolation, and integration of the datasets.\n",
                "\n",
                "### Core Tasks:\n",
                "1. **Interpolation**: Expand yearly tourist arrival statistics to monthly figures using a custom climate-festival seasonal key (low in monsoon, high in winter/summer).\n",
                "2. **Resampling**: Aggregate weekly Google Trends SVI data to monthly averages.\n",
                "3. **Merging**: Join tourism, census, and SVI datasets on district and date fields.\n",
                "4. **YoY Growth**: Calculate Year-over-Year (YoY) growth rates for tourist arrivals."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import pandas as pd\n",
                "import sys\n",
                "sys.path.append('..')\n",
                "\n",
                "# Run the cleaning pipeline\n",
                "from src.clean_data import main as run_cleaning_pipeline\n",
                "run_cleaning_pipeline()"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Inspect the cleaned dataset\n",
                "processed_path = '../data/processed/tulu_nadu_tourism_merged.csv'\n",
                "df = pd.read_csv(processed_path, parse_dates=['date'])\n",
                "print(\"Cleaned Dataset Summary:\")\n",
                "display(df.info())\n",
                "print(\"\\nFirst 10 rows of processed dataset:\")\n",
                "display(df.head(10))"
            ]
        }
    ]
    create_notebook('notebooks/02_data_cleaning.ipynb', cells_02)

    # 3. 03_eda_visualization.ipynb
    cells_03 = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# 03. Exploratory Data Analysis & Visualization\n",
                "\n",
                "This notebook generates 6 primary figures designed to explore patterns and visually support our thesis."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import pandas as pd\n",
                "import sys\n",
                "from IPython.display import Image, display as display_img\n",
                "sys.path.append('..')\n",
                "\n",
                "# Generate visualizations\n",
                "from src.visualize import main as run_visualization_pipeline\n",
                "run_visualization_pipeline()"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Display saved figures\n",
                "figures_dir = '../outputs/figures'\n",
                "plots = [\n",
                "    '01_tourist_footfall_trend.png',\n",
                "    '02_google_trends_heatmap.png',\n",
                "    '03_festival_overlay_timeline.png',\n",
                "    '04_literacy_vs_growth.png',\n",
                "    '05_correlation_matrix.png',\n",
                "    '06_district_comparison_bar.png'\n",
                "]\n",
                "\n",
                "for plot in plots:\n",
                "    plot_path = os.path.join(figures_dir, plot)\n",
                "    print(f\"\\nFigure: {plot}\")\n",
                "    display_img(Image(filename=plot_path))"
            ]
        }
    ]
    create_notebook('notebooks/03_eda_visualization.ipynb', cells_03)

    # 4. 04_trend_analysis.ipynb
    cells_04 = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# 04. Cultural Seasonality Trend Analysis\n",
                "\n",
                "In this notebook, we perform statistical tests to find out if tourist footfall and Google Trends search spikes significantly correlate with traditional festival months."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import pandas as pd\n",
                "import numpy as np\n",
                "import scipy.stats as stats\n",
                "import statsmodels.api as sm\n",
                "import statsmodels.formula.api as smf\n",
                "\n",
                "df = pd.read_csv('../data/processed/tulu_nadu_tourism_merged.csv', parse_dates=['date'])\n",
                "# Filter for Udupi and DK\n",
                "df_tn = df[df['district'].isin(['Dakshina Kannada', 'Udupi'])].copy()\n",
                "\n",
                "# Create flags for festival seasons\n",
                "# Kambala season: Nov-Mar\n",
                "df_tn['is_kambala_season'] = df_tn['month'].isin([11, 12, 1, 2, 3]).astype(int)\n",
                "# Kola season: Dec-May\n",
                "df_tn['is_kola_season'] = df_tn['month'].isin([12, 1, 2, 3, 4, 5]).astype(int)\n",
                "# Monsoon: Jun-Sep\n",
                "df_tn['is_monsoon'] = df_tn['month'].isin([6, 7, 8, 9]).astype(int)"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### Hypothesis 1: Are tourist arrivals significantly higher in Kambala/Kola seasons compared to monsoon season?"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "monsoon_arrivals = df_tn[df_tn['is_monsoon'] == 1]['tourist_arrivals']\n",
                "festival_arrivals = df_tn[df_tn['is_kambala_season'] == 1]['tourist_arrivals']\n",
                "\n",
                "t_stat, p_val = stats.ttest_ind(festival_arrivals, monsoon_arrivals, equal_var=False)\n",
                "print(f\"T-test Results (Festival vs Monsoon Arrivals):\")\n",
                "print(f\"T-statistic: {t_stat:.4f}\")\n",
                "print(f\"P-value: {p_val:.4g}\")\n",
                "\n",
                "if p_val < 0.05:\n",
                "    print(\"Statistically Significant: Reject Null Hypothesis. Tourist footfall is significantly higher in festival season.\")\n",
                "else:\n",
                "    print(\"Not Statistically Significant: Fail to reject Null Hypothesis.\")"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### Regression Analysis: Quantifying the Impact of Seasonality\n",
                "We fit an Ordinary Least Squares (OLS) model to predict log tourist arrivals using seasonal dummies."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Log transform tourist arrivals to stabilize variance\n",
                "df_tn['log_arrivals'] = np.log(df_tn['tourist_arrivals'])\n",
                "\n",
                "# Regression\n",
                "model = smf.ols('log_arrivals ~ C(month) + C(district)', data=df_tn).fit()\n",
                "print(model.summary())"
            ]
        }
    ]
    create_notebook('notebooks/04_trend_analysis.ipynb', cells_04)

    # 5. 05_forecasting.ipynb
    cells_05 = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# 05. Tourism Footfall Forecasting\n",
                "\n",
                "This notebook implements a seasonal forecasting model using `statsmodels` SARIMAX to forecast the next 12 months of tourist arrivals for Udupi district."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import pandas as pd\n",
                "import numpy as np\n",
                "import matplotlib.pyplot as plt\n",
                "import statsmodels.api as sm\n",
                "from statsmodels.tsa.statespace.sarimax import SARIMAX\n",
                "\n",
                "df = pd.read_csv('../data/processed/tulu_nadu_tourism_merged.csv', parse_dates=['date'])\n",
                "df_udupi = df[df['district'] == 'Udupi'].sort_values('date').set_index('date')\n",
                "ts_data = df_udupi['tourist_arrivals'] / 1e6  # scale to millions"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### Fitting SARIMAX(1, 1, 1)x(1, 1, 1)_12\n",
                "We set a seasonal cycle of 12 (monthly data)."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Fit model\n",
                "model = SARIMAX(ts_data, order=(1, 1, 1), seasonal_order=(1, 1, 1, 12), enforce_stationarity=False, enforce_invertibility=False)\n",
                "results = model.fit(disp=False)\n",
                "print(results.summary())"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "### Forecasting the Next 12 Months (2025)"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "forecast = results.get_forecast(steps=12)\n",
                "forecast_mean = forecast.predicted_mean\n",
                "forecast_ci = forecast.conf_int()\n",
                "\n",
                "plt.figure(figsize=(10, 5))\n",
                "plt.plot(ts_data.index, ts_data.values, label='Historical', color='#2c3e50', linewidth=2)\n",
                "plt.plot(forecast_mean.index, forecast_mean.values, label='Forecast', color='#e74c3c', linewidth=2, linestyle='--')\n",
                "plt.fill_between(forecast_ci.index, forecast_ci.iloc[:, 0], forecast_ci.iloc[:, 1], color='#e74c3c', alpha=0.15, label='95% Confidence Interval')\n",
                "\n",
                "plt.title('Udupi Tourist Footfall Forecast (Next 12 Months)', fontweight='bold', pad=15)\n",
                "plt.xlabel('Date')\n",
                "plt.ylabel('Tourist Arrivals (in Millions)')\n",
                "plt.legend()\n",
                "plt.grid(True, linestyle='--', alpha=0.5)\n",
                "plt.tight_layout()\n",
                "plt.savefig('../outputs/figures/07_tourism_forecast.png', dpi=300)\n",
                "plt.show()"
            ]
        }
    ]
    create_notebook('notebooks/05_forecasting.ipynb', cells_05)

if __name__ == "__main__":
    main()
