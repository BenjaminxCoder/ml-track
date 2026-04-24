import pandas as pd
import numpy as np

df = pd.read_csv('Week_One/day_one/transactions.csv')
print(df.shape)
print(df.head())
print(df.groupby('category')['amount'].mean())
print(df[df['is_fraud'] == 1])
df['normalized_amount'] = (df['amount'] - df['amount'].min()) / (df['amount'].max() - df['amount'].min())
print(df)