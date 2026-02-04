#%%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def main():
    # File path
    csv_path = 'nipah_competition_all_data_flattened.csv'
    
    if not os.path.exists(csv_path):
        print(f"Error: {csv_path} not found.")
        return

    # Load data
    print(f"Loading {csv_path}...")
    df = pd.read_csv(csv_path)

    # 1. Identify KD columns and calculate has_kd
    kd_cols = [c for c in df.columns if c.startswith('kd_nipah-glycoprotein-g')]
    print(f"Found {len(kd_cols)} KD columns: {kd_cols}")
    
    # Convert all KD columns to numeric
    for col in kd_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Check if entry has any valid KD value
    df['has_kd'] = df[kd_cols].notna().any(axis=1)
    
    # Filter for entries with KD
    df_kd = df[df['has_kd']].copy()
    
    if df_kd.empty:
        print("No entries with valid KD values found.")
        return
        
    print(f"Total entries with KD: {len(df_kd)}")

    # 2. Count design methods (using design_class)
    if 'design_class' not in df_kd.columns:
        print("Error: 'design_class' column not found.")
        return
        
    counts = df_kd['design_class'].value_counts()
    print("\nDesign Method (design_class) distribution for KD entries:")
    print(counts)

    # 3. Plot Pie Chart
    plt.figure(figsize=(10, 8))
    
    # Use a nice color palette
    colors = sns.color_palette("pastel")[0:len(counts)]
    
    plt.pie(
        counts, 
        labels=counts.index, 
        autopct='%1.1f%%', 
        startangle=140, 
        colors=colors,
        wedgeprops={'edgecolor': 'white', 'linewidth': 2}
    )
    
    plt.title('Design Method Distribution for Entries with KD Values', fontsize=15, pad=20)
    plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
    
    output_file = 'kd_design_method_pie.png'
    plt.tight_layout()
    plt.savefig(output_file, dpi=300)
    plt.close()
    
    print(f"\nSaved pie chart to {output_file}")

if __name__ == "__main__":
    main()
