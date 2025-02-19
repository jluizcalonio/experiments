# You and your spouse decided to let the internet name your next child. You’ve asked the great people of the web to submit their favorite names, and you’ve compiled their submissions into a Series called babynames.

import numpy as np
import pandas as pd

babynames = pd.Series([
    'Jathonathon', 'Zeltron', 'Ruger', 'Phreddy', 'Ruger', 'Chad', 'Chad',
    'Ruger', 'Ryan', 'Ruger', 'Chad', 'Ryan', 'Phreddy', 'Phreddy', 'Phreddy',
    'Mister', 'Zeltron', 'Ryan', 'Ruger', 'Ruger', 'Jathonathon',
    'Jathonathon', 'Ruger', 'Chad', 'Zeltron'], dtype='string')

# Determine how many people voted for the names ‘Chad’, ‘Ruger’, and ‘Zeltron’.
print(babynames)

# Solution 1
c = 0
for i in range(babynames.count()):
    if babynames.iloc[i] == "Chad":
        c += 1
print(c)

print("************")

# Solution 2
chad = (babynames == "Chad").sum()
ruger = (babynames == "Ruger").sum()
zeltron = (babynames == "Zeltron").sum()

names_total_series = pd.Series(
    data=[chad, ruger, zeltron],
    index=["Chad", "Ruger", "Zeltron"]
)
print(names_total_series)

print("************")
# Teacher's Solution
print(babynames.value_counts().loc[["Chad", "Ruger", "Zeltron"]])

# Explanation to Teacher's Solution
# The value_counts method returns the frequency of each unique element in sorted order from most
# frequent to least frequent.
print(babynames.value_counts())
# Output:
# Ruger          7
# Phreddy        4
# Chad           4
# Jathonathon    3
# Zeltron        3
# Ryan           3
# Mister         1
# Name: count, dtype: Int64

# You can see that babynames.value_counts is as series with indexes as unique names and data as frequency
# of these names showing up.
# Since we want to get the frequency of specific names, we use .log and the names of the names we want
# as indexes.
