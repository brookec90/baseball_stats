# Baseball Statistics Analysis (Pandas + Matplotlib)

This project analyses histroical MLB batting data using Python, pandas and matploblib.
It explores trends in home runs over time,filters active players and evaluates player value using metrics such as on-base percentage (OBP).

## About This Project
This repo is based on the Codedex intermediate tutorial "Analyse Baseball Stats with Pandas and Matplotlib"

The core structure and analysis follow the guided tutorial. 
To personalise the project, I modified the example team used in the analysis and worked through the full data-cleaning, merging and plotting workflow indepdently.

## Key Features 
- Load and clean MLB batting, salary and team datasets.
- Filter players by activity and minimum at-bats
- Merge batting stats with salary data
- Calculate OBP per dollar to identify high-value players
- Visualize trends in total home runs over time using matplotlib

## Tech Stack
- Python
- pandas
- matplotlib

# Data
CSV files used:
- 'Batting.csv'
- 'People.csv'
- 'Teams.csv'
- 'Salaries.csv'
These datasets were provided as part of the Codedex tutorial. 

## How To Run
``bash
pip install pandas matplotlib
python baseball_stats.py
