# Day 2 - Data Cleaning

## Objectives
- Identify missing values
- Handle duplicates
- Clean categorical columns
- Prepare duration and rating columns for later analysis

## Steps Perfromed
- Checked missing values across all columns
- Filled missing text fields (director,cast,country) with unknown
- Removed rows with missing 'date_added'
- Removed duplicate records
- Standardized 'type' and 'country' columns
- Filled missing values in 'rating' with "Unknown"
- Split 'duration' into:
 - duration_value(numeric)
 - duration_unit(min/Season(s))
- Saved cleaned dataset as 'netflix_titles_cleaned.csv'

## Learning Points
- Not all missing values should be dropped
- Categorical columns should preserve meaning
- Splitting mixed-format columns improves analysis
- Cleaing order matters

## Result
- Cleaned dataset ready for visualization and analysis
