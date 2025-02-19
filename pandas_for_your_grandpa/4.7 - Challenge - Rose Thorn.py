import pandas as pd
import numpy as np

# You developed a multiplayer indie game called 🌹 Rose Thorn.
# Players compete in one of two venues - the ocean or the desert.
# You track the outcome of five games between three players in a DataFrame called games.

games = pd.DataFrame({
    'bella1': ['2nd', '3rd', '1st', '2nd', '3rd'],
    'billybob': ['1st', '2nd', '2nd', '1st', '2nd'],
    'nosoup4u': ['3rd', '1st', '3rd', '3rd', '3rd'],
    'venue': ['desert', 'ocean', 'desert', 'ocean', 'desert']
})

print(games)
# #   bella1 billybob nosoup4u   venue
# # 0    2nd      1st      3rd  desert
# # 1    3rd      2nd      1st   ocean
# # 2    1st      2nd      3rd  desert
# # 3    2nd      1st      3rd   ocean
# # 4    3rd      2nd      3rd  desert

# Now you want to analyze the data.
# Convert the games DataFrame into a new DataFrame that identifies how many times each (player, placement)
# occurs per venue, specifically with venue as the row index and (player, placed) as the column MultiIndex.

# TEACHER'S SOLUTION
# The first step  is to call games.melt(id_vars='venue', var_name='player', value_name='placed')
# Conceptually, you could imagine this as stacking the columns bella1, billybob and nosoup4u into a single column
step1 = games.melt(id_vars='venue', var_name='player', value_name='placed')
step1['venue'] = pd.Categorical(step1.venue)
step1['player'] = pd.Categorical(step1.player)
step1['placed'] = pd.Categorical(step1.placed)

# Next, if you group the data by venue, player and placed, then aggregate the groups with size, we get back the count
# of rows in each group
# This tells us how many times each player got each placement for each venue amongst the triplets that actually occurred
# in the data
step2 = step1.groupby(['venue', 'player', 'placed'], observed=False).agg('size')
print(step2)

# However it's be nice if we also had groups for triplets that didn't occur
# That's why we went back to step 1 and transformed the triplets in categoricals. Check the lines
# step1['venue'] = pd.Categorical(step1.venue)
# step1['player'] = pd.Categorical(step1.player)
# step1['placed'] = pd.Categorical(step1.placed)
# Now, when we group the data in step 2, all of those unobserved triplets are actually included in the result.

# At this point, step2 is a DataFramw with a 3 level multi-index.
# If we reshape it using unstack with level=['player', 'placed'] to move the player and place levels out of the row
# index and into the column index, we get back the desired result

step3 = step2.unstack(level=['player', 'placed'])
print(step3)
