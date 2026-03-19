import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

# --- 1. Load Data & Initial Exploration ---
df = pd.read_csv('Superstore.csv', encoding='latin1') 
df.columns = df.columns.str.strip()

print("--- Data Information ---")
print(df.info())

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Descriptive Statistics ---")
print(df[['Sales', 'Quantity', 'Discount', 'Profit']].describe())

# --- 2. Data Cleaning & Feature Engineering ---
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
df['Order Year'] = df['Order Date'].dt.year  

# --- 3. Exploratory Data Analysis (EDA) ---
yearly_profit = df.groupby('Order Year')['Profit'].sum()
print("\n--- Yearly Profit Growth ---")
print(yearly_profit)

top_categories = df.groupby('Category')['Profit'].sum().sort_values(ascending=False)
print("\n--- Earnings by Category ---")
print(top_categories)

discount_analysis = df.groupby('Discount')['Profit'].mean()
print("\n--- Average Profit per Discount Percentage ---")
print(discount_analysis)

losing_states = df.groupby('State')['Profit'].sum().sort_values().head(5)
print("\n--- Top 5 Losing States ---")
print(losing_states)

# --- 4. Deep Dive: The Texas Disaster ---
texas_data = df[df['State'] == 'Texas']

texas_category_profit = texas_data.groupby('Category')['Profit'].sum().sort_values()
print("\n--- Texas Profit Analysis by Category ---")
print(texas_category_profit)

texas_sub_profit = texas_data.groupby('Sub-Category')['Profit'].sum().sort_values()
print("\n--- Top 5 Losing Sub-Categories in Texas ---")
print(texas_sub_profit.head(5))

avg_discount_texas = texas_data['Discount'].mean()
avg_discount_overall = df['Discount'].mean()

print(f"\nAverage Discount in Texas: {avg_discount_texas:.2%}")
print(f"Average Discount Overall (Company): {avg_discount_overall:.2%}")

# --- 5. Machine Learning: Profitability Prediction ---
# Create target variable (1 if profitable, 0 if loss)
df['Is_Profitable'] = (df['Profit'] > 0).astype(int)

features = ['Sales', 'Quantity', 'Discount', 'Category', 'Region', 'Segment']
X = pd.get_dummies(df[features], drop_first=True)
y = df['Is_Profitable']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)
print("\n--- Predictive Model Accuracy (Profit vs Loss) ---")
print(f"Accuracy Score: {accuracy_score(y_test, y_pred):.2%}")
print("\n--- Detailed Performance Report ---")
print(classification_report(y_test, y_pred))

# --- 6. Visualizations ---
# Plot 1: Discount vs Profit Line Chart
plt.figure(figsize=(12, 6))
sns.lineplot(x='Discount', y='Profit', data=df, color='red')
plt.title('Impact of Discount Rate on Average Profit')
plt.axhline(0, color='black', linestyle='--') 
plt.savefig("discount_vs_profit.png", dpi=300)
plt.show()

# Plot 2: Top 5 Losing States Bar Chart
losing_states.plot(kind='bar', color='salmon')
plt.title('Top 5 States Draining Company Profits')
plt.ylabel('Total Profit')
plt.tight_layout()
plt.xticks(rotation=45)
plt.savefig("losing_states.png", dpi=300)
plt.show()

# Plot 3: Texas vs California Comparison
comparison_states = df[df['State'].isin(['Texas', 'California'])] # BUG FIXED HERE
sns.barplot(x='State', y='Profit', hue='Category', data=comparison_states, estimator=sum)
plt.title('Profit Comparison: Texas (Failing) vs California (Successful) by Category')
plt.axhline(0, color='black', lw=1)
plt.savefig("texas_vs_california_profit.png", dpi=300)
plt.show()

# Plot 4: Feature Importance (Machine Learning)
importances = pd.Series(clf.feature_importances_, index=X.columns)
plt.figure(figsize=(10, 6))
importances.sort_values(ascending=True).tail(10).plot(kind='barh', color='skyblue')
plt.title('Top 10 Features Influencing Profitability')
plt.xlabel('Importance Score')
plt.savefig("feature_importance.png", dpi=300)
plt.show()

# --- 7. Business Impact Calculation (Texas Rescue Plan) ---
# 1. Filter Texas orders with discount > 20%
high_discount_texas = texas_data[texas_data['Discount'] > 0.20].copy()

# 2. Extract original sales value (before discount)
high_discount_texas['Original_Sales'] = high_discount_texas['Sales'] / (1 - high_discount_texas['Discount'])

# 3. Calculate original product cost (Cost = Sales - Profit)
high_discount_texas['Cost'] = high_discount_texas['Sales'] - high_discount_texas['Profit']

# 4. Simulate new sales with a maximum discount cap of 20%
high_discount_texas['New_Sales'] = high_discount_texas['Original_Sales'] * (1 - 0.20)

# 5. Calculate new profit after adjusting the discount
high_discount_texas['New_Profit'] = high_discount_texas['New_Sales'] - high_discount_texas['Cost']

# 6. Calculate recovered money (difference between new profit and old profit for these orders)
saved_money = high_discount_texas['New_Profit'].sum() - high_discount_texas['Profit'].sum()

# 7. Calculate total Texas profit after the rescue plan
old_texas_profit = texas_data['Profit'].sum()
new_texas_profit = old_texas_profit + saved_money

print("\n--- Business Impact: Stopping the Texas Drain ---")
print(f"Total wasted money that could be recovered: ${saved_money:,.2f}")
print(f"Actual Texas Net Profit/Loss: ${old_texas_profit:,.2f}")
print(f"Simulated Texas Net Profit (with 20% discount cap): ${new_texas_profit:,.2f}")

# --- 8. The Discount Trap Analysis ---
# Total profit for orders in the Safe Zone (0% to 20% discount)
safe_zone_profit = df[df['Discount'] <= 0.20]['Profit'].sum()

# Total loss for orders in the Danger Zone (30%+ discount)
danger_zone_loss = df[df['Discount'] >= 0.30]['Profit'].sum()

print("\n--- The Discount Trap Figures ---")
print(f"Total Profits in Safe Zone (Discount <= 20%): ${safe_zone_profit:,.2f}")
print(f"Total Losses in Danger Zone (Discount >= 30%): ${danger_zone_loss:,.2f}")

# Calculate Profit Margins
safe_zone_sales = df[df['Discount'] <= 0.20]['Sales'].sum()
danger_zone_sales = df[df['Discount'] >= 0.30]['Sales'].sum()

safe_zone_margin = (safe_zone_profit / safe_zone_sales) * 100
danger_zone_margin = (danger_zone_loss / danger_zone_sales) * 100

print(f"Profit Margin in Safe Zone: {safe_zone_margin:.2f}%")
print(f"Loss Margin in Danger Zone: {danger_zone_margin:.2f}%")

# Plot 5: The Discount Trap Bar Chart (Green for Profit, Red for Loss)
discount_profit = df.groupby('Discount')['Profit'].mean().reset_index()
plt.figure(figsize=(12, 6))

colors = ['#2ca02c' if val > 0 else '#d62728' for val in discount_profit['Profit']]
sns.barplot(x='Discount', y='Profit', data=discount_profit, palette=colors)

plt.axhline(0, color='black', linewidth=1.5)
plt.title('The Discount Trap: Profit vs Loss by Discount Rate', fontsize=16, fontweight='bold')
plt.xlabel('Discount Rate', fontsize=12)
plt.ylabel('Average Profit / Loss ($)', fontsize=12)

plt.text(0.5, 50, 'Safe Zone (Profitable)', color='green', fontsize=12, fontweight='bold')
plt.text(4.5, -50, 'Danger Zone (Loss)', color='red', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig("discount_trap_bar_chart.png", dpi=300)
plt.show()