import pandas as pd
import numpy as np

matches = pd.read_csv('Data Pack/matches.csv')
balls = pd.read_csv('Data Pack/ball_by_ball.csv')

pressure_balls = balls[balls['overid'] >= 16]

bat_pressure = pressure_balls.groupby('striker_name').agg(
    runs=('runs', 'sum'),
    balls_faced=('runs', 'count'),
    fours=('is_four', lambda x: sum(x == 1)),
    sixes=('is_six', lambda x: sum(x == 1))
).reset_index()

bat_pressure['strike_rate'] = (bat_pressure['runs'] / bat_pressure['balls_faced']) * 100
top_batsmen = bat_pressure[bat_pressure['balls_faced'] >= 20].sort_values(by='strike_rate', ascending=False).head(10)

print("=== TOP 10 BATSMEN UNDER PRESSURE ===")
print(top_batsmen[['striker_name', 'runs', 'balls_faced', 'strike_rate']])

bowl_pressure = pressure_balls.groupby('bowler_name').agg(
    runs_conceded=('runs', 'sum'),
    balls_bowled=('runs', 'count'),
    wickets=('is_wicket', lambda x: sum(x == 1))
).reset_index()

bowl_pressure['economy'] = (bowl_pressure['runs_conceded'] / bowl_pressure['balls_bowled']) * 6
top_bowlers = bowl_pressure[bowl_pressure['balls_bowled'] >= 20].sort_values(by=['economy', 'wickets'], ascending=[True, False]).head(10)

print("\n=== TOP 10 BOWLERS UNDER PRESSURE ===")
print(top_bowlers[['bowler_name', 'balls_bowled', 'economy', 'wickets']])