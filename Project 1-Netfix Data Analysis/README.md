# Netflix Data Analysis

## Project Overview
This project focuses on perfroming end-to-end analysis on the Netflix Movies & TV Shows dataset from Kaggle.
The goal is to analyze Netflix data composed of Movies & TV Shows based on genre contribution, content composition, content producing countries and content growth.

## Objectives
- To analyze how Netflix content growth over time by examining the number of titles added each year.
- To analyze the rating distribution between Movies and TV Shows.
- To analyze the average content added in the platform.
- To analyze the content contribution from different countries.

## Dataset Information
Netflix Titles Dataset
- Total Records: 8807
- Total Columns: 12
- Missing Values: (director-2634), (cast-825),(country-831),(date_added-10),(rating-4),(duration-3)
- Features:
 - show_id
 - type
 - title
 - director
 - cast
 - country
 - date_added
 - release_year
 - rating
 - duration
 - listed_in 
 - description

## Tools & Libraries Used
- Python
- Pandas 
- Matplotlib
- Seaborn
- VS Code

## Key Insights & Findings
- Movies dominates Netflix content compared to TV Shows.
- Content production increased significantly after 2015.
- The United States and India are among the top content-producing        countries.
- Most movies fall within the 80-120 minute duration range.
- Genre distribution shows strong dominance of Drama and International content.
- Content type distribution varies across countries.

## Folder Structure
### Day-wise Workflow
- **day01_data_loading**
    Loading and inspecting dataset using head(), info(), describe() and checking missing values.
- **day02_data_cleaning**
    Handling missing values, removing duplicated, converting date columns, standardizing categorical data.
- **day03_visualization**
    Creating foundational visualizations using Matplotlib to understand content distribution.
- **day04_analysis**
    Analyzing:
    - Content growth over years
    - Rating distribution
    - Duration analysis
    - Release year trends
- **day05_genre_content_composition_analysis**
    Exploring genre dominance and content_type contribution.
- **day06_country_analysis**
    Identifying top 10 content-producing countries and analyzing Movies vs TV Shows distribution across countries.

## Learning Outcome
- Data cleaning and preprocessing techniques
- Handling missing and inconsistent data
- Working with date-time conversions
- Data aggregation using 'groupby()'
- Exploding multi-value categorical columns
- Data visualization for insight generation
- Structured Git-based project tracking
