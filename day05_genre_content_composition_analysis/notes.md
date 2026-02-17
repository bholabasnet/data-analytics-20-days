# Day 5 - Genre & Content Composition Analysis

## Objectives
- To identify top genres on Netflix
- To compare Movies vs TV Shows by genre

## Observations
- In the analysis of 'Top Genres', we can see the "International Movies" with the most content contribution of that type followed by "Dramas" at second and "Comedies" at the third position. 
- The 'listed_in' colum contained multiple genres per title.
- Splitting and exploding the column allowed individual genre analysis.
- Certain genres appeared significantly more than others.

## Learning Points
- Learned to use '.str.split()' for separating categorical values.
- Used '.explode()' to normalize multi-label columns.
- Practiced grouping and counting categorical data.
- Understood the importance of cleaning spaces using '.str.strip()'.

## Result
Identified top genres dominating Netflix's content library which shows the strong presence in genres like International Movie, Drama and Comedy.