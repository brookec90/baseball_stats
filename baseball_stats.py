## codedex - intermediate project tutorial
## analyse baseball stats with pandas and matplotlib
## 09.02.2026


## imports
import pandas as pd
import matplotlib.pyplot as plt

# load batting data
batting = pd.read_csv('Batting.csv')

# filter out inactive players
# create dataframe containing only the players that had at least one 'at bat' in a given year
active_players = batting[batting['AB'] > 0]
active_players.describe()

# find top performers using group by
# find total num of career home runs for each player
batting.groupby('playerID')['HR'].sum().sort_values(ascending=False)

# graphing data by year
# find total num of home runs per yr
total_hr_by_yr = batting.groupby('yearID')['HR'].sum()

# plot graph using plt
plt.figure(figsize=(10,6))
plt.plot(total_hr_by_yr.index, total_hr_by_yr.values)

# add labels
plt.title('Total Home Runs Over Time')
plt.xlabel('Year')
plt.ylabel('Total Home RUns') 
plt.grid(True)
plt.show()


# favourite team vs the league
# group data by yr and team to find each teams home runs for x year
team_hr_per_yr = (
    batting.groupby(['yearID', 'teamID'])['HR']
    .sum()
    .reset_index()
)

# find fav team - filter by teamID
# team chosen = NYA (new york yankees, old abbrev. used)
yankees_hr = (
    team_hr_per_yr
    [team_hr_per_yr['teamID'] == 'NYA' ]
    .set_index('yearID')['HR']
)

# find league average for the yr
# NYA created 1903, so can fitler out results before then
league_avg_hr = (
    team_hr_per_yr.groupby('yearID')['HR']
    .mean()
)

league_avg_hr = league_avg_hr[league_avg_hr.index >= 1903]

# graph these two lines to put everything together in a neat graph
plt.figure(figsize=(10,6))

plt.plot(league_avg_hr.index,
         league_avg_hr.values,
         label='League Average',
         color='orange',
         linestyle='--'
         )

plt.plot(
    yankees_hr.index,
    yankees_hr.values,
    label='New York Yankees',
    color='#33006F'
)

plt.title('NY Yankees Home Runs VS League Average')
plt.xlabel('Year')
plt.ylabel('Home Runs')
plt.legend()

plt.grid(True)
plt.show()


# find players with a high on-base percentage (OBP) relative to cost

# calculate OBP - accounting for hits, walks, scrifice flies, etc
# add new column to batting table
# fill missing values to avoid nan issues
batting[['BB', 'HBP', 'SF']] = batting[['BB', 'HBP', 'SF']].fillna(0)

# create obp col
batting['OBP'] = (
    (batting['H'] + batting['BB'] + batting['HBP']) /
    (batting['AB'] + batting['BB'] + batting ['HBP'] + batting['SF'])
)

# if nan due to no plate appearances, then fill w 0
batting['OBP'] = batting['OBP'].fillna(0)

# joining w salaries table
# load data
salaries = pd.read_csv('Salaries.csv')

# merge salary data with batting data
batting_w_salary = batting.merge(
    salaries,
    on=['playerID', 'yearID', 'teamID'],
    how='left'
)

batting_w_salary.head()

# calculating value
# remove anyone w salary or OBP < 0 and also remove anyone w < 200 at bats
value_df = batting_w_salary[
    (batting_w_salary['salary'] > 0) &
    (batting_w_salary['OBP'] > 0) &
    (batting_w_salary['AB'] >= 200)
].copy()

# calc OBP per dollar $
value_df['OBP_per_dollar'] = value_df['OBP'] / value_df['salary']

value_df_sorted = value_df.sort_values(
    by='OBP_per_dollar',
    ascending=False
)

value_df_sorted[[
    'playerID',
    'yearID',
    'teamID',
    'OBP',
    'salary',
    'OBP_per_dollar'
]].head()

