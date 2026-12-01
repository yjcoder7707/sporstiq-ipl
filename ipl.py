import numpy as np
import pandas as pd

# Load cricket datasets

players = pd.read_csv("data/ipl_players_master.csv")

batting = pd.read_csv("data/ipl_batting_career_progression.csv")

bowling = pd.read_csv("data/ipl_bowling_career_progression.csv")


# Display first 5 records

print("\n     PLAYERS DATA      ")
print(players.head())

print("\n     BATTING DATA      ")
print(batting.head())

print("\n     BOWLING DATA      ")
print(bowling.head())

datasets = {
    "Players": players,
    "Batting": batting,
    "Bowling": bowling
}

for name, df in datasets.items():

    print(f"\n========== {name} ==========")

    print("Shape:", df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

    print("\nmissing values in batting dataset:")
    print(batting.isnull().sum())

    print("\nduplicate batting records:")
    print(batting.duplicated().sum())

    batting = batting.drop_duplicates()

    bowling = bowling.drop_duplicates()

    players = players.drop_duplicates()

    for df in [players, batting, bowling]:
        numeric_columns = df.select_dtypes(include="number").columns

    for col in numeric_columns:
        df[col] = df[col].fillna(df[col].median())


print("\n    TOP 10 BATTING SCORES    ")

top_scores = batting.sort_values(by="runs_scored",ascending=False)
print(top_scores[["player_name", "season", "team", "runs_scored"]].head(10))
runs_scored=batting["runs_scored"].to_numpy()
print("\n    RUNS SCORED STATISTICS    ")
print("total runs:", np.sum(runs_scored))
print("average runs:", np.mean(runs_scored))
print("maximum runs:", np.max(runs_scored))
print("minimum runs:", np.min(runs_scored))
print("median runs:", np.median(runs_scored))
print("standard deviation of runs:", np.std(runs_scored))


orange_cap = batting.sort_values(
    by="runs_scored",
    ascending=False
)

for season, data in orange_cap.groupby("season"):
    print(f"\nORANGE CAP LEADERBOARD - {season}")
    print(data[["player_name", "team", "runs_scored"]].head(10).to_string(index=False))


total_runs = batting["runs_scored"].sum()

average_runs = batting["runs_scored"].mean()

highest_score = batting["highest_score"].max()

average_strike_rate = batting["batting_strike_rate"].mean()

total_centuries = batting["hundreds"].sum()

total_fifties = batting["fifties"].sum()

total_sixes = batting["sixes"].sum()

total_fours = batting["fours"].sum()

print("\n      BATTING STATISTICS      ")

print("Total Runs:", total_runs)
print("Average Runs:", round(average_runs, 2))
print("Highest Individual Score:", highest_score)
print("Average Strike Rate:", round(average_strike_rate, 2))
print("Total Centuries:", total_centuries)
print("Total Half-Centuries:", total_fifties)
print("Total Sixes:", total_sixes)
print("Total Fours:", total_fours)

top_six_hitters=batting.sort_values(by="sixes", ascending=False)
print("\n     TOP 10 SIX HITTERS      ")
print(top_six_hitters[["player_name", "team", "sixes"]].head(10).to_string(index=False))

print("   player comparison   ")
player1 = input("Enter the name of the first player: ")
player2 = input("Enter the name of the second player: ")

print("  player data  ")
data1 = batting[batting["player_name"] == player1]
data2 = batting[batting["player_name"] == player2]

if data1.empty or data2.empty:
    print("One or both players not found in the dataset.")

else:
    print("\n  player comparison  ")
    print("\n player1:", player1)
    print(data1[["player_name", "team", "runs_scored","innings"]].to_string(index=False))
    print("\n player2:", player2)
    print(data2[["player_name", "team", "runs_scored", "innings"]].to_string(index=False))

purple_cap = bowling.sort_values(by="total_wickets", ascending=False)

print("\n     PURPLE CAP LEADERBOARD      ")
for season, data in purple_cap.groupby("season"):
    print(f"\nPURPLE CAP LEADERBOARD - {season}")
    print(data[["player_name", "team", "total_wickets"]].head(10).to_string(index=False))



total_wickets = bowling["total_wickets"].sum()

average_economy = bowling["economy_rate"].mean()

average_bowling = bowling["bowling_average"].mean()

average_strike_rate = bowling["bowling_strike_rate"].mean()

best_bowling = bowling["best_wickets"].max()

total_five_wicket_hauls = bowling["five_wicket_hauls"].sum()

total_four_wicket_hauls = bowling["four_wicket_hauls"].sum()


print("\n       BOWLING STATISTICS      ")

print("Total Wickets:", total_wickets)
print("Average Economy Rate:", round(average_economy, 2))
print("Average Bowling Average:", round(average_bowling, 2))
print("Average Bowling Strike Rate:", round(average_strike_rate, 2))
print("Best Bowling Figures:", best_bowling)
print("Total 5-Wicket Hauls:", total_five_wicket_hauls)
print("Total 4-Wicket Hauls:", total_four_wicket_hauls)

economy_leaderboard = bowling.sort_values(by="economy_rate", ascending=True)

print("\n     TOP 10 ECONOMY RATE LEADERS      ")
print(economy_leaderboard[["player_name", "team", "economy_rate"]].head(10).to_string(index=False))

qualify_bowlers = bowling[bowling["innings"] >= 5]

economy_leaderboard_qualified = qualify_bowlers.sort_values(by="economy_rate", ascending=True)

print("\n     TOP 10 QUALIFIED ECONOMY RATE LEADERS      ")
print(economy_leaderboard_qualified[["player_name", "team", "economy_rate"]].head(10).to_string(index=False))

print("\n      PLAYER COMPARISON      ")

bowler1=input("Enter the name of the first player: ")
bowler2=input("Enter the name of the second player: ")

bowler1_data = bowling[bowling["player_name"] == bowler1]
bowler2_data = bowling[bowling["player_name"] == bowler2]

if bowler1_data.empty or bowler2_data.empty:
    print("One or both players not found in the dataset.")

else:
    print("\n  Player Comparison  ")
    print("\n Player 1:", bowler1)
    print(bowler1_data[["player_name", "team", "total_wickets", "innings"]].to_string(index=False))
    print("\n Player 2:", bowler2)
    print(bowler2_data[["player_name", "team", "total_wickets", "innings"]].to_string(index=False))

team_runs=batting.groupby(["season", "team"])["runs_scored"].sum().reset_index()

print("\n    TEAM BATTING PERFORMANCE    ")

for season,data in team_runs.groupby("season"):
    best_team=data.sort_values(by="runs_scored", ascending=False)
    print(f"\nBest Batting Team - {season}")
    print(best_team.head(3).to_string(index=False))

team_wickets=bowling.groupby(["season", "team"])["total_wickets"].sum().reset_index()

print("\n     TEAM BOWLING PERFORMANCE    ")

for season,data in team_wickets.groupby("season"):
    best_team=data.sort_values(by="total_wickets", ascending=False)
    print(f"\nBest Bowling Team - {season}")
    print(best_team.head(3).to_string(index=False))

season_runs=batting.groupby("season")["runs_scored"].sum().reset_index()
season_wickets=bowling.groupby("season")["total_wickets"].sum().reset_index()

print("\n      IPL SEASON PERFORMANCE      ")

print("\ntotal runs per season:")
print(season_runs)

print("\ntotal wickets per season:")
print(season_wickets)

highest_runs_season=season_runs.idxmax()

print("\nhighest scoring season:",highest_runs_season)
print("total runs:",season_runs.max())

most_wickets_season=season_wickets.idxmax()

print("\nmost wickets season:",most_wickets_season)
print("total wickets:",season_wickets.max())

print("\n    TEAM COMPARISON    ")

team1=input("Enter the name of the first team: ")
team2=input("Enter the name of the second team: ")

bat1=batting[batting["team"].str.lower()==team1.lower()]
bat2=batting[batting["team"].str.lower()==team2.lower()]

bowl1=bowling[bowling["team"].str.lower()==team1.lower()]
bowl2=bowling[bowling["team"].str.lower()==team2.lower()]

if bat1.empty or bat2.empty or bowl1.empty or bowl2.empty:
    print("invalid team name")

else:
    print("\nteam1:",team1)
    print("total runs:",bat1["runs_scored"].sum())
    print("total wickets:",bowl1["total_wickets"].sum())
    print("total sixes:",bat1["sixes"].sum())
    print("total fours:",bat1["fours"].sum())

    print("\nteam2:",team2)
    print("total runs:",bat2["runs_scored"].sum())
    print("total wickets:",bowl2["total_wickets"].sum())
    print("total sixes:",bat2["sixes"].sum())
    print("total fours:",bat2["fours"].sum())

print("\n    MISSING VALUES IN DATASETS    ")
print("Missing values in batting dataset:")
print(batting.isnull().sum())
print("Missing values in bowling dataset:")
print(bowling.isnull().sum())

print("\n    DUPLICATE RECORDS IN DATASETS    ")
print("Duplicate records in batting dataset:")
print(batting.duplicated().sum())
print("Duplicate records in bowling dataset:")
print(bowling.duplicated().sum())

print("\n     BATTING INFORMATION      ")
batting.info()

print("\n     BOWLING INFORMATION      ")
bowling.info()

batting=batting.drop_duplicates()
bowling=bowling.drop_duplicates()

print("batting duplicates:",batting.duplicated().sum())
print("bowling duplicates:",bowling.duplicated().sum())

print("Batting Missing Values:")
print(batting.isnull().sum())

print("\nBowling Missing Values:")
print(bowling.isnull().sum())

print("\nBatting Shape:", batting.shape)
print("Bowling Shape:", bowling.shape)

# INVESTIGATE MISSING BATTING AVERAGES

missing_average = batting[
    batting["batting_average"].isnull()
]

print("\nMISSING BATTING AVERAGE RECORDS")

print(missing_average[["player_name", "season", "innings", "not_outs", "runs_scored"]].to_string(index=False))

batting = batting.drop(columns=["country"])
bowling = bowling.drop(columns=["country"])

print("Batting Columns:", batting.columns.tolist())
print("Bowling Columns:", bowling.columns.tolist())

print("\nBatting Missing Values:")
print(batting.isnull().sum())

print("\nBowling Missing Values:")
print(bowling.isnull().sum())
