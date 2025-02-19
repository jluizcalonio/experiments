# After accidentally leaving an ice chest of fish and shrimp in your car for a week while you were on vacation, you’re
# now in the market for a new vehicle 🚗.
# Your insurance didn’t cover the loss, so you want to make sure you get a good deal on your new car.

# Given a Series of car asking_prices and another Series of car fair_prices, determine which cars for
# sale are a good deal.
# In other words, identify cars whose asking price is less than their fair price.

import numpy as np
import pandas as pd

asking_prices = pd.Series([5000, 7600, 9000, 8500, 7000], index=['civic', 'civic', 'camry', 'mustang',
                                                                 'mustang'])
fair_prices = pd.Series([5500, 7500, 7500], index=['civic', 'mustang', 'camry'])

print(asking_prices)
# civic      5000
# civic      7600
# camry      9000
# mustang    8500
# mustang    7000
# dtype: int64

print(fair_prices)
# civic      5500
# mustang    7500
# camry      7500
# dtype: int64

# The result should be a list of integer indices corresponding to the good deals in asking_prices.

all_fair_prices = fair_prices.loc[asking_prices.index]
print(all_fair_prices)
off_market_prices = asking_prices - fair_prices
print(off_market_prices)
below_fair_prices = (off_market_prices < 0).reset_index(drop=True)
print(below_fair_prices.loc[below_fair_prices].index.to_list())

# Solution Breakdown
asking_prices - fair_prices
# It uses the index labels to subtract the fair prices from each asking price.
# The problem with this is that the indexes get ordered alphabetically, so another approach is needed.

# So the following approach is to get the corresponding fair price for each asking price.
# To get that, we can use fair_prices.loc and feed it the index labels from asking_prices:
# fair_prices.loc[asking_prices.index]
# Then, we can store that result in a new variable:
all_fair_prices = fair_prices.loc[asking_prices.index]
print(all_fair_prices)
# Output:
# civic      5500
# civic      5500
# camry      7500
# mustang    7500
# mustang    7500
# dtype: int64

# Then, we assign to a new variable "off_market_prices" the result of asking_prices - all_fair_prices,
# so the good deals are going to be negative values in this series:
off_market_prices = asking_prices - all_fair_prices
print(off_market_prices)
# Output:
# civic      -500
# civic      2100
# camry      1500
# mustang    1000
# mustang    -500
# dtype: int64

# Next, we create a variable "below_fair_prices" which stores all the off_market_prices variable results that are
# lesser than 0, that is, negative:
below_fair_prices = off_market_prices < 0
# This gives us a boolean series, with True for negative values and False for positive ones:
print(below_fair_prices)
# Output:
# civic       True
# civic      False
# camry      False
# mustang    False
# mustang     True
# dtype: bool

# We'll also chain that with .reset_index(drop=True) to reset the index labels back to numbers instead of car names:
below_fair_prices = (off_market_prices < 0).reset_index(drop=True)  # Note: if we type False, the column "index" will
# be created and the car names will be maintained under that column.
print(below_fair_prices)
# Output:
# 0     True
# 1    False
# 2    False
# 3    False
# 4     True
# dtype: bool

# Now, our goal is to get the index values corresponding to True in this Series. We achieve this with the following:
# below_fair_prices.loc[below_fair_prices]
# We can start with this, it shows the Subseries that has only the True elements from the Series.
print(below_fair_prices.loc[below_fair_prices])
# Output:
# 0    True
# 4    True
# dtype: bool

# Now, the next step is to chain that with .index.to_list(), to get back the index values in a list format
# (which is the format the challenge asks for):
print(below_fair_prices.loc[below_fair_prices].index.to_list())
# Output: [0, 4]  # And this is the final result.
