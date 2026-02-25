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
Source: Olist Brazilian E-Commerce Dataset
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

## Project Structure

Project 3-Olist_Ecommerce/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── scripts/
│
├── README.md
└── notes.md

## Data Modeling Strategy
🔹Step 1 – Revenue Foundation
- Aggregated order_items to calculate revenue per order
- Created 'orders_revenue.csv'
- Merged with orders table

🔹Step 2 – Time-Based Aggregation
- Created monthly revenue trend table
- Calculated revenue growth %

🔹Step 3 - 

## Key KPIs
Total Revenue -	13,591,643.7
Total Orders -	99,441
Average Order Value	- 136.68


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
- Top sellers by revenue
- Product category performance
- Revenue concentration analysis

## Daily Progress Log
### Day 09 – Revenue Foundation
- Built revenue aggregation
- Created orders_revenue table
- Calculated Total Revenue & AOV

### Day 10 – Monthly Trend
- Created monthly_trend table
- Calculated revenue growth %

## Technical Learnings
- Multi-table joins
- Aggregation logic
- Time-series grouping
- KPI calculation
- Business-focused analysis mindset



