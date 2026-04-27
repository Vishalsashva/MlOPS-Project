import pandas as pd
import numpy as np
import os

def generate_water_data(n_samples=2500, filepath='data/raw/water_potability.csv'):
    np.random.seed(42)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    data = {
        'ph': np.random.normal(7.0, 1.5, n_samples),
        'Hardness': np.random.normal(196, 32, n_samples),
        'Solids': np.random.normal(22000, 8700, n_samples),
        'Chloramines': np.random.normal(7.1, 1.5, n_samples),
        'Sulfate': np.random.normal(333, 41, n_samples),
        'Conductivity': np.random.normal(426, 80, n_samples),
        'Organic_carbon': np.random.normal(14.2, 3.3, n_samples),
        'Trihalomethanes': np.random.normal(66.3, 16.1, n_samples),
        'Turbidity': np.random.normal(3.9, 0.7, n_samples),
    }
    
    # Generate Potability target somewhat dependent on features
    df = pd.DataFrame(data)
    
    # Let's create a probability for potability
    # e.g., safe pH is ~ 6.5 - 8.5
    ph_safe = (df['ph'] >= 6.5) & (df['ph'] <= 8.5)
    hardness_safe = df['Hardness'] < 250
    sulfate_safe = df['Sulfate'] < 350
    chloramines_safe = df['Chloramines'] < 4.0 # stricter
    
    prob = 0.1 \
         + 0.4 * ph_safe \
         + 0.2 * hardness_safe \
         + 0.2 * sulfate_safe \
         - 0.1 * chloramines_safe
    
    prob = np.clip(prob, 0.05, 0.95)
    
    df['Potability'] = np.random.binomial(1, prob)
    
    # Add some NaNs to simulate real world data
    for col in df.columns[:-1]:
        mask = np.random.random(len(df)) < 0.05
        df.loc[mask, col] = np.nan
        
    df.to_csv(filepath, index=False)
    print(f"Data saved to {filepath} with shape {df.shape}")
    print(df['Potability'].value_counts())

if __name__ == '__main__':
    generate_water_data()
