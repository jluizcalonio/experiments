import pandas as pd
import numpy as np

# You suspect your local grocery’s been price gouging the ground beef.
# You and some friends decide to track the price of ground beef every day for 10 days.
# You’ve compiled the data into a Series called beef_prices, whose index represents the day
# of each recording.

generator = np.random.default_rng(123)
beef_prices = pd.Series(
    data=np.round(generator.uniform(low=3, high=5, size=10), 2),
    index=generator.choice(10, size=10, replace=False)
)

print(beef_prices)
# 4    4.36
# 8    3.11
# 2    3.44
# 0    3.37
# 6    3.35
# 9    4.62
# 3    4.85
# 5    3.55
# 1    4.64
# 7    4.78
# dtype: float64

# For example, beef was priced 3.37 on the first day, 4.64 on the second day, etc.
# Determine which day had the biggest price increase from the prior day.

# ------------------------- My solution (didn't work"
# maior entre dia x e dia x-1

# beef_prices_prior_day = beef_prices.apply(series_index_minus(beef_prices))
# print(beef_prices_prior_day)

# beef_prices_prior_day = beef_prices.iloc[1:10.to] - (beef_prices.iloc[0:10])
beef_prices_afer = beef_prices.iloc[1:10].to_numpy()
beef_prices_prior = beef_prices.iloc[0:9].to_numpy()
# print(beef_prices_prior)
beef_prices_differences = pd.Series(
    data=beef_prices_afer - beef_prices_prior,
    index=beef_prices.index[1:10]
)
print(beef_prices_differences)

# Teacher's solution
beef_prices.sort_index(inplace=True)
beef_prices_prev = beef_prices.shift(periods=1)
daily_changes = beef_prices - beef_prices_prev
print(daily_changes.idxmax())  # Output: 9

# Explanation:
# Step 1
beef_prices.sort_index(inplace=True)
# Sorts series by index labels. Uses inplace=True to modify the data in place.
# With this, we can interpret the first value of beef_prices as the price of beef on the first day.
# The second value as the price of beef on the second day and so on...

# Step 2
# To get the day with the highest increase in price,
# we need to calculate the difference in price from one day to the next.

# In other words, we want to build a Series where each element represents the change in price
# from the previous day.

# So if we create a Series representing prior day's prices (beef_prices_prev),
# then we can do beef_prices - beef_prices_prev.
# The result has to be a Series where we get the daily price changes.

# Now, let's create a Series representing prior day's prices with the shift method:
beef_prices_prev = beef_prices.shift(periods=1)
# The shift method returns the values of a Series offset by a specific amount.
# With the parameter periods=1, it means the new Series' elements will return the nth - 1 value of the previous Series.
# That means the index 1 of the new Series will return index 0 of the previous one and so on.
# Note that, since the index 0 of the previous Series has no predecessor, it will return NaN in the new Series.
# Let's compare the two Series:

# beef_prices (original Series)     # beef_prices_prev (new Series)
# 0    3.37                         # 0    NaN
# 1    4.64                         # 1    3.37
# 2    3.44                         # 2    4.64
# 3    4.85                         # 3    3.44
# 4    4.36                         # 4    4.85
# 5    3.55                         # 5    4.36
# 6    3.35                         # 6    3.55
# 7    4.78                         # 7    3.35
# 8    3.11                         # 8    4.78
# 9    4.62                         # 9    3.11

# Now let's get the daily price changes by doing the original Series - the new Series:
daily_changes = beef_prices - beef_prices_prev
print(daily_changes)
# 0     NaN
# 1    1.27
# 2   -1.20
# 3    1.41
# 4   -0.49
# 5   -0.81
# 6   -0.20
# 7    1.43
# 8   -1.67
# 9    1.51
# dtype: float64

# Now, to get the index of the largest value in the Series, we use the idxmax method.
daily_changes.idxmax()

# We want to do that because the exercise asked for the day with the highest increase,
# and since the index is composed of the respective day of each price change,
# we have to find the INDEX with the highest increase and not the highest increase per se.
print(daily_changes.idxmax())
# We can see the day when the highest increase occurred was day (index) 9.
