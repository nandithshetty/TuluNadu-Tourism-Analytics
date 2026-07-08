import os
import pandas as pd
import numpy as np
# pyrefly: ignore [missing-import]
import matplotlib.pyplot as plt
import seaborn as sns

# Premium styling setup
def apply_premium_style():
    """
    Applies custom styling to matplotlib/seaborn plots for a professional, 
    editorial dashboard aesthetic.
    """
    sns.set_theme(style="whitegrid")
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['font.sans-serif'] = ['Helvetica', 'Arial', 'DejaVu Sans', 'Outfit', 'Inter']
    plt.rcParams['figure.titlesize'] = 16
    plt.rcParams['axes.titlesize'] = 14
    plt.rcParams['axes.labelsize'] = 11
    plt.rcParams['xtick.labelsize'] = 9
    plt.rcParams['ytick.labelsize'] = 9
    plt.rcParams['grid.color'] = '#f0f0f0'
    plt.rcParams['axes.edgecolor'] = '#dddddd'
    plt.rcParams['axes.linewidth'] = 0.8
    plt.rcParams['figure.dpi'] = 150

# Custom Color Palette
PALETTE = {
    'DK': '#008080',       # Deep Teal
    'Udupi': '#ffb59c',    # Soft Coral
    'KA_Avg': '#64748b',   # Slate Grey (Tertiary Container)
    'Kambala': '#76d6d5',  # Primary Teal
    'Kola': '#ffb59c',     # Secondary Soft Coral
    'Aati': '#b7c8e1',     # Tertiary Blue-Grey
    'Tulu_Nadu': '#bdc9c8' # On-Surface-Variant
}

def plot_tourist_footfall(df, output_dir):
    """
    1. Line chart — tourist footfall trend (2015–2024) for DK & Udupi vs Karnataka average per district.
    """
    plt.figure(figsize=(10, 5))
    
    # Calculate state average per district (assume 30 districts)
    ka_df = df[df['district'] == 'Karnataka Total'].copy()
    ka_df['tourist_arrivals'] = ka_df['tourist_arrivals'] / 30.0
    ka_df['district'] = 'Karnataka (Dist. Avg)'
    
    dk_df = df[df['district'] == 'Dakshina Kannada']
    udupi_df = df[df['district'] == 'Udupi']
    
    # Aggregate yearly data to clean up the line plot
    dk_yearly = dk_df.groupby('year')['tourist_arrivals'].sum() / 1e7
    udupi_yearly = udupi_df.groupby('year')['tourist_arrivals'].sum() / 1e7
    ka_yearly = ka_df.groupby('year')['tourist_arrivals'].sum() / 1e7
    
    years = dk_yearly.index
    
    plt.plot(years, dk_yearly, marker='o', linewidth=2.5, color=PALETTE['DK'], label='Dakshina Kannada')
    plt.plot(years, udupi_yearly, marker='s', linewidth=2.5, color=PALETTE['Udupi'], label='Udupi')
    plt.plot(years, ka_yearly, linestyle='--', linewidth=2, color=PALETTE['KA_Avg'], label='Karnataka District Avg')
    
    # Highlight pandemic drop
    plt.axvspan(2020, 2021, color='red', alpha=0.07, label='COVID-19 Pandemic')
    
    plt.title('Annual Tourist Footfall Trends (2015–2024)', fontweight='bold', pad=15)
    plt.xlabel('Year', labelpad=10)
    plt.ylabel('Tourist Arrivals (in Crores / 10M)', labelpad=10)
    plt.xticks(years)
    plt.legend(frameon=True, facecolor='white', edgecolor='#dddddd')
    plt.tight_layout()
    
    plt.savefig(os.path.join(output_dir, '01_tourist_footfall_trend.png'), dpi=300)
    plt.close()
    print("Saved plot 1: Tourist footfall trends")

def plot_google_trends_heatmap(df, output_dir):
    """
    2. Heatmap — Google Trends interest by month x keyword.
    """
    plt.figure(figsize=(10, 6))
    
    # Extract Google Trends columns
    svi_cols = [col for col in df.columns if col.startswith('svi_')]
    
    # Filter for Udupi (we can use either since SVI is same state-level)
    sub_df = df[df['district'] == 'Udupi'].copy()
    
    # Pivot or group by month to get month-of-year average
    monthly_svi = sub_df.groupby('month')[svi_cols].mean()
    
    # Rename columns for nicer labels
    monthly_svi.columns = [col.replace('svi_', '').replace('_', ' ').title() for col in monthly_svi.columns]
    
    # Months names
    month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    monthly_svi.index = month_names
    
    sns.heatmap(monthly_svi.T, annot=True, fmt=".1f", cmap="YlGnBu", cbar_kws={'label': 'Search Volume Index (0-100)'})
    
    plt.title('Average Google Search Interest by Month (IN-KA)', fontweight='bold', pad=15)
    plt.xlabel('Month', labelpad=10)
    plt.ylabel('Keyword / Search Term', labelpad=10)
    plt.xticks(rotation=0)
    plt.tight_layout()
    
    plt.savefig(os.path.join(output_dir, '02_google_trends_heatmap.png'), dpi=300)
    plt.close()
    print("Saved plot 2: Google Trends heatmap")

def plot_festival_overlay(df, output_dir):
    """
    3. Overlay chart — festival calendar bands over tourism footfall timeline.
    """
    # Use 2022-2024 to make the seasonality spikes highly readable
    sub_df = df[(df['district'] == 'Udupi') & (df['year'] >= 2022)].copy()
    sub_df = sub_df.sort_values('date')
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Plot footfall
    ax.plot(sub_df['date'], sub_df['tourist_arrivals'] / 1e6, color='#2c3e50', linewidth=3, label='Udupi Monthly Arrivals')
    ax.set_ylabel('Tourist Arrivals (in Millions)', color='#2c3e50', fontweight='bold')
    ax.tick_params(axis='y', labelcolor='#2c3e50')
    
    # Shading festival seasons
    # Kambala season: Nov-Mar
    # Kola season: Dec-May
    # Aati month: mid-Jul to mid-Aug
    # We will shade for each year in the subset
    shaded_years = sorted(sub_df['year'].unique())
    
    first_kambala = True
    first_kola = True
    first_aati = True
    
    for y in shaded_years:
        # Kambala: Nov (y) to Mar (y+1) or Jan-Mar of current year
        ax.axvspan(pd.to_datetime(f"{y}-11-01"), pd.to_datetime(f"{y}-12-31"), 
                   color=PALETTE['Kambala'], alpha=0.1, 
                   label='Kambala Season (Nov–Mar)' if first_kambala else "")
        ax.axvspan(pd.to_datetime(f"{y}-01-01"), pd.to_datetime(f"{y}-03-31"), 
                   color=PALETTE['Kambala'], alpha=0.1)
        first_kambala = False
        
        # Kola: Dec to May
        ax.axvspan(pd.to_datetime(f"{y}-12-01"), pd.to_datetime(f"{y}-12-31"), 
                   color=PALETTE['Kola'], alpha=0.08)
        ax.axvspan(pd.to_datetime(f"{y}-01-01"), pd.to_datetime(f"{y}-05-31"), 
                   color=PALETTE['Kola'], alpha=0.08, 
                   label='Kola/Nagamandala (Dec–May)' if first_kola else "")
        first_kola = False
        
        # Aati: Mid-Jul to Mid-Aug
        ax.axvspan(pd.to_datetime(f"{y}-07-15"), pd.to_datetime(f"{y}-08-15"), 
                   color=PALETTE['Aati'], alpha=0.15, 
                   label='Aati Month (Jul–Aug)' if first_aati else "")
        first_aati = False
        
    plt.title('Festival Seasonality Shading Over Udupi Tourist Footfall (2022–2024)', fontweight='bold', pad=15)
    plt.xlabel('Timeline', labelpad=10)
    
    # Add second axis for Google Trends (e.g. Kambala and Kola search volume)
    ax2 = ax.twinx()
    ax2.plot(sub_df['date'], sub_df['svi_kambala'], color=PALETTE['Kambala'], linestyle=':', alpha=0.8, linewidth=1.5, label='Kambala Search SVI')
    ax2.plot(sub_df['date'], sub_df['svi_kola'], color=PALETTE['Kola'], linestyle='-.', alpha=0.8, linewidth=1.5, label='Kola Search SVI')
    ax2.set_ylabel('Search Volume Index (SVI)', color='#8e44ad')
    ax2.tick_params(axis='y', labelcolor='#8e44ad')
    
    # Combine legends
    lines, labels = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines + lines2, labels + labels2, loc='upper left', frameon=True, facecolor='white', edgecolor='#dddddd')
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '03_festival_overlay_timeline.png'), dpi=300)
    plt.close()
    print("Saved plot 3: Festival overlay timeline")

def plot_literacy_vs_growth(df, output_dir):
    """
    4. Bar chart — literacy rate vs tourism growth rate by district.
    """
    # Exclude State Total
    sub_df = df[df['district'].isin(['Dakshina Kannada', 'Udupi'])].copy()
    
    # Average YoY Growth Rate (2016-2024)
    avg_growth = sub_df.groupby('district')['tourist_arrivals_yoy_growth'].mean()
    
    # Census Literacy Rates
    literacy = sub_df.groupby('district')['literacy_rate'].first()
    
    plot_data = pd.DataFrame({
        'Literacy Rate (%)': literacy,
        'Avg Tourist Growth Rate (% YoY)': avg_growth
    }).reset_index()
    
    fig, ax1 = plt.subplots(figsize=(8, 5))
    
    # Set width of bars
    width = 0.35
    x = np.arange(len(plot_data['district']))
    
    bar1 = ax1.bar(x - width/2, plot_data['Literacy Rate (%)'], width, color='#34495e', label='Literacy Rate (%)')
    ax1.set_ylabel('Literacy Rate (%)', color='#34495e', fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(plot_data['district'], fontweight='bold')
    ax1.tick_params(axis='y', labelcolor='#34495e')
    ax1.set_ylim(0, 100)
    
    # Second y-axis for Growth Rate
    ax2 = ax1.twinx()
    bar2 = ax2.bar(x + width/2, plot_data['Avg Tourist Growth Rate (% YoY)'], width, color=PALETTE['DK'], label='Avg Growth (% YoY)')
    ax2.set_ylabel('Avg Tourist Growth Rate (% YoY)', color=PALETTE['DK'], fontweight='bold')
    ax2.tick_params(axis='y', labelcolor=PALETTE['DK'])
    
    plt.title('District Literacy Rate vs. Average Tourism Growth Rate (2016–2024)', fontweight='bold', pad=15)
    
    # Combined Legend
    bars = [bar1, bar2]
    labels = [b.get_label() for b in bars]
    ax1.legend(bars, labels, loc='upper center', bbox_to_anchor=(0.5, -0.15), ncol=2, frameon=True)
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '04_literacy_vs_growth.png'), dpi=300)
    plt.close()
    print("Saved plot 4: Literacy vs. growth")

def plot_correlation_matrix(df, output_dir):
    """
    5. Correlation matrix — trends interest vs actual visitor numbers.
    """
    # Exclude State Total
    sub_df = df[df['district'].isin(['Dakshina Kannada', 'Udupi'])].copy()
    
    cols_to_corr = ['tourist_arrivals', 'svi_kambala', 'svi_kola', 'svi_aati', 'svi_tulu_nadu', 'svi_udupi_tourism', 'svi_mangalore_tourism']
    
    # Calculate Pearson correlation
    corr_matrix = sub_df[cols_to_corr].corr()
    
    # Clean names for plotting
    clean_names = {
        'tourist_arrivals': 'Tourist Arrivals',
        'svi_kambala': 'SVI Kambala',
        'svi_kola': 'SVI Kola',
        'svi_aati': 'SVI Aati',
        'svi_tulu_nadu': 'SVI Tulu Nadu',
        'svi_udupi_tourism': 'SVI Udupi Tourism',
        'svi_mangalore_tourism': 'SVI Mangalore Tourism'
    }
    corr_matrix = corr_matrix.rename(index=clean_names, columns=clean_names)
    
    plt.figure(figsize=(9, 7))
    sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", vmin=-1, vmax=1, fmt=".2f", linewidths=0.5, square=True)
    
    plt.title('Correlation Matrix: Google Search SVI vs. Tourist Arrivals', fontweight='bold', pad=20)
    plt.tight_layout()
    
    plt.savefig(os.path.join(output_dir, '05_correlation_matrix.png'), dpi=300)
    plt.close()
    print("Saved plot 5: Correlation matrix")

def plot_district_comparison(df, output_dir):
    """
    6. Bar map/chart - District-wise comparison of overall cumulative visitor arrivals (2015-2024).
    """
    plt.figure(figsize=(8, 5))
    
    sub_df = df[df['district'].isin(['Dakshina Kannada', 'Udupi'])].copy()
    
    # Group by district and sum total visitors
    total_visitors = sub_df.groupby('district')['tourist_arrivals'].sum() / 1e7 # convert to Crores
    
    colors = [PALETTE['DK'], PALETTE['Udupi']]
    
    bars = plt.bar(total_visitors.index, total_visitors.values, color=colors, width=0.5, edgecolor='#333333', linewidth=0.5)
    
    # Add values on top of bars
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2.0, yval + 0.5, f"{yval:.2f} Cr", ha='center', va='bottom', fontweight='bold')
        
    plt.title('Total Tourist Arrivals (2015–2024)', fontweight='bold', pad=15)
    plt.ylabel('Cumulative Tourists (in Crores / 10M)', labelpad=10)
    plt.ylim(0, max(total_visitors.values) * 1.15)
    plt.tight_layout()
    
    plt.savefig(os.path.join(output_dir, '06_district_comparison_bar.png'), dpi=300)
    plt.close()
    print("Saved plot 6: District comparison")

def main():
    print("Starting visualization pipeline...")
    
    # Resolve project root directory
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    
    # Paths
    processed_data_path = os.path.join(base_dir, 'data', 'processed', 'tulu_nadu_tourism_merged.csv')
    output_dir = os.path.join(base_dir, 'outputs', 'figures')
    
    os.makedirs(output_dir, exist_ok=True)
    
    # Check if data exists
    if not os.path.exists(processed_data_path):
        print(f"Error: Processed data file not found at {processed_data_path}. Please run clean_data.py first.")
        return
        
    # Load data
    df = pd.read_csv(processed_data_path, parse_dates=['date'])
    
    # Apply theme
    apply_premium_style()
    
    # Generate all plots
    plot_tourist_footfall(df, output_dir)
    plot_google_trends_heatmap(df, output_dir)
    plot_festival_overlay(df, output_dir)
    plot_literacy_vs_growth(df, output_dir)
    plot_correlation_matrix(df, output_dir)
    plot_district_comparison(df, output_dir)
    
    print("Visualization pipeline completed successfully! All plots saved in outputs/figures/")

if __name__ == "__main__":
    main()
