import pandas as pd
import numpy as np

# Sample dataset
data = {
    'Name': ['A', 'B', 'C', 'D', 'E', 'F'],
    'Score': [55, 60, 58, 59, 300, 57]  # 300 is an outlier
}

df = pd.DataFrame(data)

# Calculate z-scores
df['z_score'] = (df['Score'] - df['Score'].mean()) / df['Score'].std()

# Filter out outliers (z-score > 2 or < -2)
threshold = 2
filtered_df = df[np.abs(df['z_score']) < threshold]

print("Original Data:")
print(df)
print("\nFiltered Data (Outliers Removed):")
print(filtered_df)