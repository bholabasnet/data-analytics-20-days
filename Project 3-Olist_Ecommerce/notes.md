# Project 3 - Olist E-Commerce Business Analysis

## Project Overview 
### Objective
Perform end-to-end business analytics on a real-world multi-table e-commerce dataset to simulate a production-level data analytics workflow.

### Business Questions
- How is revenue trending over time?
- Who are the most valuable customers?
- What is the repeat purchase behavior?
- How efficient is delivery performance?
- Which sellers and products drive revenue?

## Dataset Overview
Source:Brazilian E-Commerce Public Dataset by Olist (Kaggle)
Type: Multi-table relational dataset

**Core Tables Used**
- orders
- order_items
- order_payments
- customers
- sellers
- products
- geolocation
- category translation

## Data Modeling Strategy
🔹Step 1 – Revenue Foundation
- Aggregated order_items to calculate revenue per order
- Created 'orders_revenue.csv'
- Merged with orders table

🔹Step 2 – Time-Based Aggregation
- Created monthly revenue trend table
- Calculated revenue growth %

🔹Step 3 - Geographical Aggregation
- Calculated revenue by state
- Calculated orders by state
- Calculated AOV by state
- saved processed table for further analysis, if needed..

🔹Step 4- Category Aggregation
- Calculated revenue by category
- Calculated orders by category
- Calculated AOV by category
- Saved processed dataset 

🔹Step 5- Customer Behaviour and RFM Aggregation
- Calculated:
 - Total Order per Customer
 - Total Revenue per Customer
 - First Order Date
 - Last Order Date
 - Average Orders per Customer 
 - Repeat Customer Rate
- Calculated RFM value
- Created RFM Table

🔹Step 6- Delivery and Logistics Performance Analysis
- Calculated:
 - Delivery Days
 - Delay Days
 - Average Delivery Days
 - Late Delivery percentage
- Created delivery performance metrics
- Created delivery performance segement by state

🔹Step 7- Seller Marketplace Analysis
- Calculated:
 - Seller Revenue Concentration
 - Average Revenue per Seller
 - Revenue Trend Over Time
 - Active Seller Count
 
## Key KPIs
- Total Revenue: 13,591,643.70
- Total Orders: 99,441
- Average Order Value: 136.68

## Analysis Phases
🔹 Phase 1 – Revenue & Sales Trend Analysis
- Revenue per order
- Monthly revenue trend
- Growth rate
- Seasonality detection

🔹 Phase 2 – Customer Behavior
- RFM segmentation
- Repeat purchase rate
- Customer lifetime value (basic level)

🔹 Phase 3 – Delivery & Logistics
- Delivery time analysis
- Late delivery %
- Shipping performance by state

🔹 Phase 4 – Seller & Product Insights
- Revenue by product category
- Top 10 revenue-generating categories
- Average Order Value (AOV) by category
- Revenue concentration analysis (Top 10 share)


## Daily Progress Log
### Day 09 – Revenue Data Modeling Foundation
#### Work Completed
- Aggregated 'order_items' to calculate revenue per order
- Created 'orders_revenue.csv'
- Merged revenue data with orders table
- Calculated:
  - Total Revenue
  - Total Orders
  - Average Order Value (AOV)

#### Key Insights
Established the revenue foundation required for all future business analysis.



### Day 10 – Revenue Trend & Geographical Analysis
#### Time-Based Analysis
- Created monthly revenue trend table
- Calculated monthly order volume
- Computed Month-over-Month revenue growth
- Identified seasonality patterns

#### Geographical Analysis
- Calculated revenue by state
- Calculated total orders by state
- Computed Average Order Value (AOV) by state

#### Product Category Analysis
- Calculated revenue by product category
- Identified Top 10 revenue-generating categories
- Calculated Average Order Value (AOV) by category
- Measured revenue concentration (Top 10 share ~63%)

#### Key Insights
- Revenue shows steady growth from 2016-12 to 2017-03.
- Highest revenue month: 2017-11.
- Revenue drops sharply after 2018-08 (likely incomplete data).
- Order growth is proportional to revenue growth.
- SP (São Paulo) is the top revenue-generating state (~5M).
- Revenue concentration exists but is not extreme.
- Revenue dominance in SP is primarily volume-driven.
- Top 3 revenue categories:
 - beleza_saude
 - relogios_presentes
 - cama_mesa_banho
- Revenue is moderately concentrated, with Top 10 categories contributing ~63% of total revenue.
- PCS category has the highest AOV.
- High-revenue categories are volume driven.
- High-AOV categories are price-driven (premium segment behaviour).

### Day 11 - Customer Behaviour & RFM
#### Customer Data Modeling
- created `customer_summary.csv`
- Aggregated;
 - Total Orders per Customer
 - Total Revenue per Customer
 - First Order Date
 - Last Order Date
- Calculated:
 - Average Orders per Customer -> 1.03
 - Repeat Customer Rate -> 3%

#### RFM Analysis Implementation
- Built RFM table using:
 - Recency-> Days since last purchase
 - Frequency-> Total orders per customer
 - Monetary-> Total revenue per customer
- Generated:
 - `rfm-table.csv`
 - RFM Scores(1-5 scale)
 - Segment Classification

 #### Customer Segmentation Results
 - Lost : 55006
 - At Risk : 19540
 - New Customer : 17971
 - Loyal : 805
 - Champion : 36

#### Key Business Insights
- Majority of customers are Lost (~59%) → High churn environment.
- Repeat purchase rate is very low (3%) → Marketplace is acquisition-heavy.
- Very small Loyal & Champion base → Strong retention opportunity.
- Business growth depends heavily on continuous new customer acquisition.

#### Strategic Interpretation
The platform:
- Has strong acquisition
- Has weak retention
- Shows high churn behavior
- Has limited revenue concentration among elite customers
This creates future opportunities for:
- Retention strategy modeling
- Customer lifetime value analysis
- Churn prediction modeling

### Day 12 - Delivery and Logistics Performance Analysis
#### Delivery Data Modeling
- Filtered delivered orders
- Calculated:
 - Delivery Days(Actual delivery time)
 - Delay Days(Actual vs Estimated difference)
- Created delivery performance metrics

#### Delivery KPIs
- Average Delivery Days analyzed
- Late Delivery Percentage calculated
- Delivery performance segmented by state

#### Delivery vs Customer Satisfaction
- Merged delivery metrics with review dataset
- Aggregated:
 - Average delivery days by review score
 - Late delivery percentage by review score
- Calculated Pearson Correlation between:
 - Review Score
 - Late Delivery
#### Correlation Result
- -0.9373 (Strong Negative Correlation)

#### Key Business Insights
- Late delivery significantly reduces review scores.
- States like AL show higher delivery delay rates.
- Logistics performance is directly linked to customer satisfaction.
- Improving delivery efficiency can improve retention and brand perception.

### Day 13 Seller Marketplace Analysis
#### Seller Revenue Concentration
- Total Sellers: 2970
- Total 18% sellers generate 80% of total revenue
- Top 5% sellers generate ~53% of revenue

#### Seller Performance by State
 Top State:SP
- Revenue Share: 64%
- Sellers: 1769
- Average Revenue per Seller: ~4810

#### Seller Performance by Category
Top Categories:
- health_beauty(Highly competitive)
- watches_gifts(High seller power,high avg revenue)
- bed_bath_table(Balanced structure)

#### Seller Revenue Trend Over Time
- Revenue trend upward overall
- Active seller count also increasing
- December 2016 shows temporary dip
- Growth resumes steadily afterward

#### Key Insights
-  Marketplace follows a strong Pareto distribution. Revenue is highly concentrated among top-tier sellers.
- SP dominance is volume-driven(seller-density), not extreme seller efficiency.
- Categories show different competitive dynamics-- fragmented,balanced and concentrated markets.
- Marketplace is in expansion phase with growing seller participation and revenue scaling.

#### Conclusion
- Revenue concentration risk
- Geographic dependency
- Category-level structural differences
- Healthy ecosystem growth trend

## Data Assets Generated
- orders_revenue.csv
- monthly_trend.csv
- state_revenue.csv
- orders_by_state.csv
- aov_by_state.csv
- revenue_by_category.csv
- orders_by_category.csv
- aov_by_category.csv
- orders_revenue_dataset.csv
- customer_summary.csv
- rfm-table.csv
- delivery_by_state.csv
- delivery_summary.csv
- delivery_vs_review.csv
- seller_category_summary.csv
- seller_pareto_analysis.csv
- seller_state_summary.csv
- seller_summary.csv

## Technical Learnings
- Multi-table joins
- Aggregation logic
- Time-series grouping
- KPI calculation
- Business-focused analysis mindset
- Revenue modeling from transactional data


