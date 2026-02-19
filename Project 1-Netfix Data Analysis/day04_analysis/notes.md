# Day 4 - Content Growth Analysis

## Objectives
- To analyze how Netflix content grown over time by examining the number of titles added each year.
- To analyze the rating distribution between Movies and TV Shows.
- To analyze the average content added in the platform.
- To analyze the content contribution from different countries.

## Observations
- A significant spike in content addtion was observed around 2018-2019.
- Movies were added in larger numbers compared to TV Shows in most years.
- The dataset contains both "release_year" and "date_added" which represent different timelines.
- "date_added" needed conversion to datetime format before analysis.
- After extracting "added_year" content growth trend became visible.

## Learning Points
- Understanding the importance of handling missing values before analysis.
- There were some similar terms to know their actual value in analysis, such as
 - release_year -> when the content was produced by the creator
 - date_added -> when Netflix added it into their platform
 - added_year -> it is only the year extracted from 'date_added'
- There were some import functions used in today's analysis like
 - value_counts().sort_index()
 - groupby()
 - Basic matplotlib plotting functions

 ## Result
 - Netflix content library showed rapid growth between 2016 and 2019, with peak content addition around 2018-2019.
 - Movies consistency was ahead compared to TV Shows.
 
