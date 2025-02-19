import pandas as pd
import numpy as np

# Always use series vectorization instead of for loops
# Because vectorization is way faster and more efficient
# Let's check the series containing one million values
x = pd.Series(np.random.uniform(low=1, high=2, size=10**6))

# Finding the mean / average
# This code will take too long to finish
def average(series):
    avg = 0.0
    for i in range(x.size):
        avg += x.iloc[i]/x.size

        return avg

# print(average(x))

# While this simple pandas command is way faster
x.mean()
print(x.mean())
