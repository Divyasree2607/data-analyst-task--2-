import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("cleaned_online_retail.csv")

# Feature engineering
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['Revenue'] = df['Quantity'] * df['UnitPrice']

# Create subplots (2 rows × 2 columns)
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# -----------------------------------
# 1. Histogram (Quantity)
# -----------------------------------
axes[0, 0].hist(df['Quantity'])
axes[0, 0].set_title("Quantity Distribution")

# -----------------------------------
# 2. Bar Chart (Top Countries)
# -----------------------------------
df['Country'].value_counts().head(10).plot(kind='bar', ax=axes[0, 1])
axes[0, 1].set_title("Top Countries")

# -----------------------------------
# 3. Scatter Plot (Quantity vs Revenue)
# -----------------------------------
axes[1, 0].scatter(df['Quantity'], df['Revenue'])
axes[1, 0].set_title("Quantity vs Revenue")

# -----------------------------------
# 4. Heatmap (Correlation)
# -----------------------------------
corr = df[['Quantity', 'UnitPrice', 'Revenue']].corr()
sns.heatmap(corr, annot=True, ax=axes[1, 1])
axes[1, 1].set_title("Correlation Heatmap")

# Adjust layout
plt.tight_layout()

# Show all plots in one figure
plt.show()