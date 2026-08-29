# CodeAlpha Task 2 — Exploratory Data Analysis (EDA)

## Project
Exploratory Data Analysis of the book dataset created in Task 1.

## Objective
Ask meaningful questions, inspect the dataset structure, identify patterns and anomalies, test simple assumptions using descriptive statistics and visualizations, and identify data-quality issues.

## Dataset
The analysis uses `books_scraped_dataset.csv` from Task 1.

## Questions Asked
1. How many books are in the dataset?
2. What are the data types of the variables?
3. Are there missing or duplicate records?
4. What are the average and median book prices?
5. How are book ratings distributed?
6. Which books are the most expensive?
7. Are there potential price outliers?
8. Is there an apparent relationship between rating and price?

## Analysis Performed
- Dataset shape and data types
- Missing-value check
- Duplicate check
- Price conversion from text to numeric
- Rating conversion from words to numbers
- Descriptive statistics
- IQR-based potential outlier detection
- Price distribution histogram
- Rating distribution bar chart
- Price-versus-rating scatter plot

## Current Dataset Results
- Records analyzed: 20
- Total missing cells: 0
- Duplicate rows: 0
- Mean price: £38.05
- Median price: £41.38
- Minimum price: £13.99
- Maximum price: £57.25
- Mean rating: 2.85/5

## How to Run

```bash
pip install pandas matplotlib
python eda_analysis.py
```

The script generates:
- `eda_cleaned_dataset.csv`
- `price_distribution.png`
- `rating_distribution.png`
- `price_vs_rating.png`

## Important
The EDA uses the dataset generated from Task 1. If the Task 1 scraper is rerun and the dataset changes, rerun this EDA so the findings correspond to the new data.

## Conclusion
The project demonstrates the complete EDA workflow: asking questions, inspecting structure, cleaning variables, calculating statistics, visualizing distributions/relationships, and checking for possible anomalies.
