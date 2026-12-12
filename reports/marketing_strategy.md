# Customer Segmentation & CLV Prediction
## Marketing Strategy Report

### 1. Project Overview
This project uses machine learning to segment retail customers and predict their future spending behaviour. The objective is to help businesses understand customer groups and develop suitable marketing strategies.

### 2. Data Analysis
The project uses retail transaction data.

The following steps were performed:
- Data cleaning and preprocessing.
- RFM feature engineering.
- Log transformation and StandardScaler.
- K-Means clustering.
- PCA-based 3D visualization.
- Customer profiling and CLV prediction.

### 3. Customer Segmentation
The K-Means model identified two customer segments.

**Cluster 0:**
- Average Recency: 134.09 days.
- Average Frequency: 1.67.
- Average Monetary: £495.59.
- Interpretation: Less recently active and lower-spending customers.

**Cluster 1:**
- Average Recency: 25.89 days.
- Average Frequency: 8.44.
- Average Monetary: £4,539.60.
- Interpretation: More recently active and higher-spending customers.

### 4. Customer Lifetime Value Prediction
A Ridge Regression model was used to predict customer spending during the final three months of the historical dataset.

Actual and predicted spending values were generated for customer-level analysis.

Note: This is a historical holdout spending prediction, not a validated 12-month lifetime value forecast.

### 5. Customer Retention Strategy
The project generates basic retention recommendations:

- Loyalty Rewards: Encourage repeat purchases from customers assigned to the higher-value segment.
- Re-engagement Offers: Encourage inactive customers to purchase again.

These recommendations are rule-based and require further validation.

### 6. Proposed Marketing Budget Allocation
The following is a proposed pilot allocation, not an allocation derived from measured campaign ROI:

- 60% – Customer acquisition targeting audiences similar to higher-value customers.
- 25% – Re-engagement campaigns for less-active customers.
- 15% – Marketing experiments and performance testing.

The allocation should be reviewed using actual campaign performance data.

### 7. Interactive Dashboard
A Streamlit dashboard was developed with:
- Customer and revenue KPIs.
- Customer segment exploration.
- Segment profile analysis.
- Spending distribution visualization.
- Individual customer exploration.
- CLV prediction results.

### 8. Limitations
- Only two customer segments were identified.
- The CLV model predicts historical holdout spending rather than true future 12-month CLV.
- Retention recommendations are basic rule-based suggestions.
- Marketing budget allocation is a proposed pilot and is not based on campaign ROI data.

### 9. Conclusion
This project demonstrates how machine learning can support customer segmentation, spending prediction, and data-driven marketing planning. The interactive dashboard makes customer insights easier to explore and understand.