import pandas as pd
import numpy as np

dates = pd.date_range("1995-12-01", periods=9)

df = pd.DataFrame(np.random.randn(9, 4), index=dates, columns=["Rendimento", "Despesas", "Uno", "Dos"])
# print(df.dtypes)

df.head()

rpg_games_df = pd.read_csv("../rpg_games_on_steam/rpg_steam_clean.csv")
# print(rpg_games_df)
print(rpg_games_df.columns)

# print(rpg_games_df["game_title"])

# Get the first row
print(rpg_games_df.loc[0])

# Get the first row's game_title - game_title is the name of the column
print(rpg_games_df.loc[0]["game_title"])

# Print the first 10 game titles and their release prices
# print("First ten games")
# for _ in range(0, 10):
#     print(f"TITLE: {rpg_games_df.loc[_]['game_title']} | RELEASE PRICE: U${rpg_games_df.loc[_]['release_price']}")

print(rpg_games_df.loc[0, "game_title"])
print(rpg_games_df.iloc[0, 1])

filtered_df = rpg_games_df[rpg_games_df["release_price"] > 39.99]
print(rpg_games_df.columns)
print(filtered_df.columns)

# for _ in range(0, 10):
#     print(rpg_games_df.loc[_])
print(rpg_games_df.loc[0])
print(filtered_df.loc[7])
# for _ in range(0, 10):
#     print(filtered_df.loc[_])
