import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def main():
    # File path
    csv_path = 'nipah_competition_cleaned_metrics.csv'
    output_plot = 'kd_vs_ipsae_plot.png'

    if not os.path.exists(csv_path):
        print(f"Error: {csv_path} not found.")
        return

    # Load data
    df = pd.read_csv(csv_path)

    # Convert to numeric, errors='coerce' will turn non-numeric values into NaN
    df['KD_mean'] = pd.to_numeric(df['KD_mean'], errors='coerce')
    df['boltz2_ipSAE'] = pd.to_numeric(df['boltz2_ipSAE'], errors='coerce')

    # Drop rows with missing values in either column
    df_clean = df.dropna(subset=['KD_mean', 'boltz2_ipSAE'])

    if df_clean.empty:
        print("No valid data points found after cleaning.")
        return

    # Create plot
    plt.figure(figsize=(10, 7))
    sns.set_style("whitegrid")

    # Use a scatter plot with hue for design class if available
    if 'Design_class' in df_clean.columns:
        sns.scatterplot(data=df_clean, x='boltz2_ipSAE', y='KD_mean', hue='Design_class', alpha=0.7)
    else:
        sns.scatterplot(data=df_clean, x='boltz2_ipSAE', y='KD_mean', alpha=0.7)

    # Set y-axis to log scale for KD values
    plt.yscale('log')
    plt.xlabel('boltz2 ipSAE', fontsize=12)
    plt.ylabel('KD_mean (M)', fontsize=12)
    plt.title('KD_mean vs boltz2 ipSAE', fontsize=14)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()

    # Save and show
    plt.savefig(output_plot, dpi=300)
    print(f"Plot saved to {output_plot}")

if __name__ == "__main__":
    main()
