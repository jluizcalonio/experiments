import pandas as pd
import numpy as np

# You’re organizing a competitive rock-skipping league. 6 coaches and 20 players have signed up.
# Your job is to randomly and fairly determine the teams, assigning players to coaches.
# Keep in mind that some teams will have three players and some teams will have four players.
# Given a Series of coaches and a Series of players, create a Series of random coach-to-player mappings.
# The resulting Series should have coach names in its index and corresponding player names in its values.

coaches = pd.Series(['Aaron', 'Donald', 'Joshua', 'Peter', 'Scott', 'Stephen'], dtype='string')
players = pd.Series(['Asher', 'Connor', 'Elizabeth', 'Emily', 'Ethan', 'Hannah', 'Isabella', 'Isaiah', 'James',
                     'Joshua', 'Julian', 'Layla', 'Leo', 'Madison', 'Mia', 'Oliver', 'Ryan', 'Scarlett', 'William',
                     'Wyatt'], dtype='string')

print(coaches)
# 0      Aaron
# 1     Donald
# 2     Joshua
# 3      Peter
# 4      Scott
# 5    Stephen
# dtype: string

print(players)
# 0         Asher
# 1        Connor
# 2     Elizabeth
# 3         Emily
# 4         Ethan
# 5        Hannah
# 6      Isabella
# 7        Isaiah
# 8         James
# 9        Joshua
# 10       Julian
# 11        Layla
# 12          Leo
# 13      Madison
# 14          Mia
# 15       Oliver
# 16         Ryan
# 17     Scarlett
# 18      William
# 19        Wyatt
# dtype: string

# coach-to-players:
# "Coach1   "Player1
# "Coach1   "Player2
# "Coach1   "Player3
# "Coach2   "Player4
# "Coach2   "Player5
# "Coach2   "Player6
# "Coach2   "Player7

coaches_repeated = coaches.repeat(np.ceil(3 / len(coaches)))

shuffled_indices = np.tile(np.random.permutation(coaches_repeated.values), len(players) // len(coaches_repeated) + 1)[:len(players)]

team = pd.Series(players.values, index=shuffled_indices)

print(team.sort_index())

# Teacher's solution

coaches = coaches.sample(frac=1, random_state=2357)
players = players.sample(frac=1, random_state=7532)
repeats = np.ceil(len(players) / len(coaches)).astype('int64')
coaches_repeated = pd.concat([coaches] * repeats).head(len(players))
result = players.copy()
result.index = pd.Index(coaches_repeated, name='coach')
print(result)

# Step-by-step explanation
# 1: Randomly sort coaches and players
# coaches = coaches.sample(frac=1, random_state=2357)
# players = players.sample(frac=1, random_state=7532)
# frac=1 means randomly sample 100% of the series values
# By default it happend without replacement, so in essence we are randomly shuffling each series.

# 2: Repeat the coaches series so that it's at least as long as the players series
# repeats = np.ceil(len(players) / len(coaches)).astype('int64')
# With the help of the numpy ceil method, I repeat the coaches series 4 times.
# .astype('int64') makes sure the result is an int and not a float
# Without .astype('int64') it the result would be 3.3333333333... and not 4.

# 3: Wrap the coaches series in a list and multiply it by repeats variable, which has the value of 4
print([coaches] * repeats)
# This will produce 4 lists, each will have 4 elements, each of which is a reference to the coaches series

# 4: Then, I can wrap that with pd.concat, which concatenates a sequence of series into a single series
# coaches_repeated = pd.concat([coaches] * repeats)

# 5: The problem is, this series has 24 elements, which is a bit longer than the players series.
# So we can chain it with .head(len(players)) to pick out the first 20 values
# coaches_repeated = pd.concat([coaches] * repeats).head(len(players))

# 6: Then, we'll copy the players series to a variable called result
# result = players.copy()
# And set its index equal to the coach values we generated in the last step
# result.index = pd.Index(coaches_repeated, name='coach')