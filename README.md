# 🛒 Superstore Profitability Analysis: Uncovering the Discount Trap

## 📌 Executive Summary
In this project, I analyzed historical data from a large retail store in the United States, containing over 10,000 sales transactions. Despite high sales volumes, the store was suffering from unexplained financial losses in specific regions. 

Through deep Exploratory Data Analysis (EDA) using **Python** and interactive dashboarding in **Power BI**, I successfully identified the root causes of these profit leaks. Furthermore, I built a predictive Machine Learning model to flag high-risk, losing orders in advance, and developed a data-driven pricing strategy to save the Texas branch from major financial drains.

---

## 🛠️ Tools & Tech Stack
* **Data Cleaning & Analysis:** Python (Pandas, NumPy)
* **Data Visualization:** Python (Matplotlib, Seaborn), Power BI
* **Predictive Modeling (ML):** Scikit-Learn (Random Forest Classifier)
* **Interactive Dashboarding:** Microsoft Power BI (DAX, Data Modeling, Cross-filtering)

---

## 🎯 Business Problem
The store faced a classic retail dilemma: **Declining overall profits despite increasing sales volumes.** The goal of this project was to answer three main questions:
1. Where are the losses occurring geographically, and across which product categories?
2. Does the current discount policy drive profitability or destroy it?
3. Can we predict in advance whether an incoming order will be profitable or result in a loss?

---

## 💡 Key Insights & Data Story

### 1. The Geographic Drain (The Texas Disaster)
Mapping the total profit/loss across the US revealed that **Texas** is the biggest drain on company resources, generating a massive net loss of **-$25,729.36**, followed by Ohio and Pennsylvania. 

![Dashboard Overview](https://github.com/moh01239/Profit-Margin-Analysis-Pricing-Strategy/blob/main/images/superstore.png?raw=true)

### 2. The Discount Trap
By analyzing the relationship between discounts and profit margins, a clear threshold was discovered:
* **The Safe Zone:** Discounts of 10% or 20% generate excellent profits.
* **The Danger Zone:** Once a discount exceeds **20%**, the average profit drops below zero. Discounts of 30%+ result in guaranteed, disastrous losses.
* **Business Impact:** The open-ended discount policy consumed approximately 32% of the company's hard-earned gross profit. 

![The Discount Trap](https://github.com/moh01239/Profit-Margin-Analysis-Pricing-Strategy/blob/main/images/discount_trap_bar_chart.png?raw=true)

### 3. Category Performance Contrast
* **Cash Cows:** 'Technology' and 'Office Supplies' generate the highest profit margins and offset losses incurred by other sectors.
* **The Bleeding Category:** 'Furniture', despite high sales volume, yields disproportionately low returns and is the primary driver of losses when combined with high discounts.

### 4. Machine Learning & Predictive Analytics
I built a **Random Forest Classifier** to predict the risk of future orders. The model achieved an accuracy of **81.5%**. The AI algorithm confirmed that the **"Discount"** rate is the most critical feature influencing profitability, significantly outweighing sales volume or quantity.

![Feature Importance](https://github.com/moh01239/Profit-Margin-Analysis-Pricing-Strategy/blob/main/images/Top%2010%20Features%20Influencing%20Profitability.png?raw=true)

---

## 🚀 Actionable Strategic Recommendations
Based on the data simulation, enforcing a strict cap on discounts can transform the struggling branches:

1. **Impose a Cap on Instant Discounts:** Strictly prohibit discounts exceeding **20%** in all states—especially in Texas—unless approved by senior management.
2. **Restructure the Furniture Category:** Either reduce overall shipping costs or raise base prices for furniture to offset severely eroded profit margins.

**💰 Direct Financial ROI:** Implementing a 20% discount cap in Texas alone recovers **$53,238.86** in wasted funds, turning a -$25K loss into a **+$27K clean profit**.

---

## 📂 Project Structure
* `Superstore.csv`: The raw dataset used for the analysis.
* `Superstore.py`: The Python code containing data cleaning, EDA, and Machine Learning models.
* `superStore.pbix`: The interactive Power BI dashboard file.
* `reportstore.pdf`: The finalized summary report of the dashboard.
* `images/`: Directory containing screenshots of charts and dashboards.

---
*Feel free to explore the code and the dashboard! If you have any questions or feedback, let's connect on [LinkedIn](https://www.linkedin.com/in/mohammed-abu-oadeh-571094281/)*
