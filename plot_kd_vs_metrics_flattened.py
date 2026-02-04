#%%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import numpy as np

def main():
    # File path
    csv_path = 'nipah_competition_all_data_flattened.csv'
    
    if not os.path.exists(csv_path):
        print(f"Error: {csv_path} not found.")
        return

    # Load data
    print(f"Loading {csv_path}...")
    df = pd.read_csv(csv_path)

    # 1. Identify KD columns and calculate KD_mean
    # Columns are like kd_nipah-glycoprotein-g, kd_nipah-glycoprotein-g_2, etc.
    kd_cols = [c for c in df.columns if c.startswith('kd_nipah-glycoprotein-g')]
    print(f"Found {len(kd_cols)} KD columns: {kd_cols}")
    
    # Convert all KD columns to numeric
    for col in kd_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Calculate row-wise mean of KD columns (ignoring NaNs)
    df['KD_mean'] = df[kd_cols].mean(axis=1)

    # 1.5 Identify ESMFold pLDDT columns and calculate mean
    esm_cols = [c for c in df.columns if c.startswith('esmfold_plddt')]
    print(f"Found {len(esm_cols)} ESMFold pLDDT columns: {esm_cols}")
    for col in esm_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    df['ESMFold_pLDDT_mean'] = df[esm_cols].mean(axis=1)

    # 2. Define plotting parameters
    metrics = {
        'boltz2_ipsae_nipah-glycoprotein-g': ('boltz2 ipSAE', 'kd_vs_ipsae_flattened.png'),
        'boltz2_iptm_nipah-glycoprotein-g': ('boltz2 ipTM', 'kd_vs_iptm_flattened.png'),
        'boltz2_plddt_nipah-glycoprotein-g': ('boltz2 pLDDT', 'kd_vs_plddt_flattened.png'),
        'ESMFold_pLDDT_mean': ('ESMFold pLDDT', 'kd_vs_esmfold_plddt_flattened.png')
    }

    sns.set_style("whitegrid")
    
    for metric_col, (label, output_file) in metrics.items():
        if metric_col not in df.columns:
            print(f"Warning: {metric_col} not found in CSV. Skipping...")
            continue
            
        # Convert metric to numeric
        df[metric_col] = pd.to_numeric(df[metric_col], errors='coerce')
        
        # Clean data for this plot
        df_plot = df.dropna(subset=['KD_mean', metric_col])
        
        if df_plot.empty:
            print(f"No valid data points for {metric_col}. Skipping...")
            continue
            
        print(f"Plotting {label} with {len(df_plot)} points...")
        
        plt.figure(figsize=(10, 7))
        
        # Use Design_class if it exists
        if 'design_class' in df.columns:
            sns.scatterplot(data=df_plot, x=metric_col, y='KD_mean', hue='design_class', style='design_class', alpha=0.7)
        else:
            sns.scatterplot(data=df_plot, x=metric_col, y='KD_mean', alpha=0.7)
            
        plt.yscale('log')
        plt.xlabel(label, fontsize=12)
        plt.ylabel('KD_mean (M)', fontsize=12)
        plt.title(f'KD_mean vs {label}', fontsize=14)
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.tight_layout()
        
        plt.savefig(output_file, dpi=300)
        plt.close()
        print(f"Saved {output_file}")

if __name__ == "__main__":
    main()
