import pandas as pd

df = pd.read_csv('TSLA.csv')
df['prev'] = df['Close'].shift(1)

# Calculate daily return (percentage change from previous close)
df['daily_return'] = ((df['Close'] - df['prev']) / df['prev']) * 100

# Save to new CSV with the previous close column
df.to_csv('TSLA_with_prev_close.csv', index=False)