# Toronto Island Ferry Ticket Analysis

## Project Overview

This project analyzes Toronto Island Ferry ticket activity using Python and Pandas.

The goal is to understand ferry usage patterns, including sales, redemptions, hourly activity, and busy periods.

## Dataset

The dataset contains Toronto Island Ferry ticket activity records.

Main columns:

- `_id` - Unique record identifier
- `Timestamp` - Date and time of the activity
- `Redemption Count` - Number of redeemed tickets
- `Sales Count` - Number of tickets sold

The dataset contains 261,538 records.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Visual Studio Code

## Data Analysis

The following analysis was performed:

1. Loaded the dataset using Pandas.
2. Checked the dataset structure and data types.
3. Checked for missing values.
4. Checked for duplicate records.
5. Generated statistical summaries.
6. Extracted year, month, day, and hour from the timestamp.
7. Calculated total activity.
8. Analyzed ferry activity by hour.
9. Compared sales and redemptions.
10. Analyzed weekday and weekend activity.
11. Calculated correlations between sales and redemptions.
12. Created visualizations.

## Key Findings

### Busiest Hours

The highest average ferry activity occurs around midday.

The busiest hours identified were:

- 12 PM
- 11 AM
- 1 PM
- 2 PM
- 3 PM

Therefore, ferry activity is highest approximately between 11 AM and 2 PM.

### Sales and Redemptions

Sales and redemption counts have a strong positive relationship.

The correlation between Sales Count and Redemption Count is approximately:

**0.918**

This indicates that higher ticket sales are generally associated with higher ticket redemptions.

## Visualizations

The project generates the following charts:

- Average Ferry Activity by Hour
- Average Sales by Hour
- Average Redemptions by Hour
- Sales vs Redemptions
- Average Ferry Activity by Day

All visualizations are stored in the `Outputs` folder.

## Project Structure

```text
PROJECT 1
│
├── Data
│   └── Toronto Island Ferry Tickets.csv
│
├── Notebook
│
├── Outputs
│   ├── activity_by_day.png
│   ├── activity_by_hour.png
│   ├── sales_by_hour.png
│   ├── redemptions_by_hour.png
│   ├── sales_vs_redemptions.png
│   └── cleaned_ferry_data.csv
│
├── eda.py
└── README.md