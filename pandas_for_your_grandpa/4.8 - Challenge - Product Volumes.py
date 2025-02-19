import pandas as pd
import numpy as np

# Given a Series of product descriptions like “birch table measures 3’x6’x2'”,
# estimate the volume of each product. (Note: 3' means 3 "feet" in the imperial system of units.)

descriptions = pd.Series([
    "soft and fuzzy teddy bear, product dims: 1'x2'x1', shipping not included",
    "birch table measures 3'x6'x2'",
    "tortilla blanket ~ sleep like a fajita ~ 6'x8'x1'",
    "inflatable arm tube man | 12'x1'x1' when inflated",
    "dinosaur costume -- 6'x4'x2' -- for kids and small adults"
], dtype='string')

print(descriptions)

# TEACHER'S SOLUTION 1
# This part r"(\d+)'x(\d+)'x(\d+)'" is a regular expression, and every (\d+) is a capture group because they're enclosed
# with parentheses.
# Inside each capture group is a regular expression pattern. In this case, they're all \d+.
# In regex (regular expression), \d means any digit so it matches any number zero through nine.
# And + means one or more matches.

# So when we do descriptions.str.extract and pass this regex, it looks for one or more digits, followed by 'x,
# followed by one or more digits, followed by 'x, followed by one or more digits, followed by '.
# And what gets returned is a DataFrame with the values identified by each capture group.

# srt.extract returns strings, but we'll convert this do int using .astype('int64')
dims = descriptions.str.extract(r"(\d+)'x(\d+)'x(\d+)'").astype('int64')

# And then we can do dims.product(axis=1) to do row products calculating the volume of each product.
print(dims.product(axis=1))

# TEACHER'S SOLUTION 2
# The 2nd solution is nearly the same, except it uses str.extractall with one capture group (r"(\d+)'")
# This returns one or more occurrences of one or more digits following an apostrophe (')
# Which is a little less bulletproof than the previous solution
# But it works for this example
# Then I convert dims from string to int using .astype('int64')
dims = descriptions.str.extractall(r"(\d+)'").astype('int64')

# And since the index of dims is a multi-index of input row match number pairs,
# I want to group the data by unput row, so level 0 of the multi index.
# And aggregate the groups taking the product of Series values (.agg(pd.Series.product))
dims.groupby(dims.index.get_level_values(0)).agg(pd.Series.product)

print(dims.groupby(dims.index.get_level_values(0)).agg(pd.Series.product))


