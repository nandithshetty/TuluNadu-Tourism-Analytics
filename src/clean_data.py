import os
import pandas as pd
import numpy as np

def interpolate_monthly_tourism(yearly_df):
    """
    Interpolates yearly tourist arrivals into monthly figures based on a seasonal 
    weight distribution representing climate and festival seasons.
    """
    # Coastal Karnataka weights (Udupi & Dakshina Kannada) - sharp monsoon dips, high winter/summer peaks
    coastal_weights = {
        1: 0.11,  # Jan
        2: 0.10,  # Feb
        3: 0.09,  # Mar
        4: 0.10,  # Apr
        5: 0.11,  # May
        6: 0.04,  # Jun (Monsoon start)
        7: 0.03,  # Jul (Peak monsoon)
        8: 0.04,  # Aug (Monsoon continues)
        9: 0.05,  # Sep
        10: 0.08, # Oct
        11: 0.12, # Nov (Kambala season starts)
        12: 0.13  # Dec (Peak holiday/festivals)
    }
    
    # State-level weights (Karnataka Total) - smoother monsoon dips, consistent urban/heritage travel
    state_weights = {
        1: 0.10,
        2: 0.09,
        3: 0.08,
        4: 0.09,
        5: 0.10,
        6: 0.06,
        7: 0.05,
        8: 0.06,
        9: 0.07,
        10: 0.09,
        11: 0.10,
        12: 0.11
    }
    
    monthly_rows = []
    
    for idx, row in yearly_df.iterrows():
        year = int(row['year'])
        district = row['district']
        arrivals = row['tourist_arrivals']
        
        weights = coastal_weights if district in ['Dakshina Kannada', 'Udupi'] else state_weights
        
        for month in range(1, 13):
            # Construct date as first of the month
            date_str = f"{year}-{month:02d}-01"
            month_arrivals = int(arrivals * weights[month])
            
            monthly_rows.append({
                'date': pd.to_datetime(date_str),
                'year': year,
                'month': month,
                'district': district,
                'tourist_arrivals': month_arrivals
            })
            
    return pd.DataFrame(monthly_rows)

def main():
    print("Starting data cleaning and integration pipeline...")
    
    # Resolve project root directory
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    
    # Paths
    tourism_raw_path = os.path.join(base_dir, 'data', 'raw', 'karnataka_tourism_raw.csv')
    census_raw_path = os.path.join(base_dir, 'data', 'raw', 'census_2011_raw.csv')
    trends_raw_path = os.path.join(base_dir, 'data', 'raw', 'google_trends_raw.csv')
    processed_dir = os.path.join(base_dir, 'data', 'processed')
    
    os.makedirs(processed_dir, exist_ok=True)
    
    # 1. Load raw data
    tourism_raw = pd.read_csv(tourism_raw_path)
    census_raw = pd.read_csv(census_raw_path)
    trends_raw = pd.read_csv(trends_raw_path, parse_dates=['date'], index_col='date')
    
    print("Loaded raw files successfully.")
    
    # 2. Interpolate monthly tourism
    print("Interpolating annual tourism data to monthly time series...")
    tourism_monthly = interpolate_monthly_tourism(tourism_raw)
    
    # 3. Aggregate Google Trends to Monthly (mean search interest)
    print("Aggregating weekly Google Trends search interest to monthly averages...")
    trends_monthly = trends_raw.resample('MS').mean()  # 'MS' is Month Start
    trends_monthly = trends_monthly.reset_index()
    trends_monthly['year'] = trends_monthly['date'].dt.year
    trends_monthly['month'] = trends_monthly['date'].dt.month
    
    # Rename columns to avoid collision and clarify they are search volume indices (SVI)
    svi_cols = {col: f"svi_{col.lower().replace(' ', '_')}" for col in trends_monthly.columns if col not in ['date', 'year', 'month']}
    trends_monthly = trends_monthly.rename(columns=svi_cols)
    
    # 4. Merge tourism monthly data with Census demographics
    print("Merging tourism monthly data with Census demographics...")
    # Karnataka Total will have nulls for district-specific census, which we will handle/flag
    merged_df = pd.merge(tourism_monthly, census_raw, on='district', how='left')
    
    # 5. Merge with Google Trends
    print("Merging with Google Trends search data...")
    # Merge based on year and month
    merged_df = pd.merge(merged_df, trends_monthly.drop(columns=['date']), on=['year', 'month'], how='left')
    
    # Calculate tourism growth rates YoY (year-over-year growth for the same month)
    print("Calculating Year-over-Year (YoY) tourist growth rates...")
    merged_df = merged_df.sort_values(['district', 'date']).reset_index(drop=True)
    merged_df['tourist_arrivals_yoy_growth'] = merged_df.groupby(['district'])['tourist_arrivals'].pct_change(12) * 100.0
    
    # Fill leading NaNs for YoY growth with 0 or keep as NaN (standard practice is NaN for first year)
    
    # Save the processed dataset
    output_path = os.path.join(processed_dir, 'tulu_nadu_tourism_merged.csv')
    merged_df.to_csv(output_path, index=False)
    print(f"Processed dataset saved to: {output_path}")
    print("Data cleaning pipeline completed successfully!")

if __name__ == "__main__":
    main()
