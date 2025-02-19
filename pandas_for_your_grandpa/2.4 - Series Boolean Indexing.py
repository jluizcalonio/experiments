import pandas as pd
import numpy as np

foo = pd.Series([1, 20, 3, 11, 19, 99])

print(foo < 20)
# Output:
# 0     True
# 1    False
# 2     True
# 3     True
# 4     True
# 5    False
# dtype: bool

# Boolean indexing by index alignment
mask = foo < 20
print(foo.loc[mask])  # Print only the elements whose index label matches the ones that are True in mask
# Output:
# 0     1
# 2     3
# 3    11
# 4    19
# dtype: int64

# Same output as above with this oneliner:
print(foo.loc[foo < 20])

# Note that if you change the indexes of foo after you assigned the mask variable, you may get unwanted results
foo.index = [1, 0, 2, 3, 4, 5]
print(foo.loc[mask])
# 0    20  Note that it returns this element, even though each element in mask should be lesser than 20
# 2     3
# 3    11
# 4    19
# dtype: int64
# This happens beacause of the index alignment explained in line 18.
# If you want to include or exclude values of foo by corresponding positions of True and False values by using mask,
# use numpy. Check below.

# Boolean indexing by position
print(foo.loc[mask.to_numpy()])
# Output:
# 1     1
# 2     3
# 3    11
# 4    19
# dtype: int64
# We can see that the 2nd, 3rd, 4th and 5th values of mask are True, so we get back the 2nd, 3rd, 4th and 5th values of foo.

# Combining boolean Series together
# use & for 'and' and | for 'or'
ages = pd.Series(
    data=[42, 43, 14, 18, 1],
    index=["peter", "lois", "chris", "meg", "stewie"]
)
print(ages)

genders = pd.Series(
    data=["female", "female", "male", "male", "male"],
    index=["lois", "meg", "chris", "peter", "stewie"],
    dtype="string"
)
print(genders)

# Who's a male younger than 18?
mask = (genders == "male") & (ages < 18)
print(mask.loc[mask])

# Use ~ to negate (NOT). In our case we can determine who is NOT a male and NOT younger than 18.
# In other words, who is a female and at least 18. Compare:
print(mask)
print(~mask)

# When you combine bolean series make sure to wrap the conditions between parentheses, otherwise, it will return an error.
print(ages.loc[(ages >= 10) & (ages <= 30)])  # Good!
print(ages.loc[ages >= 10 & ages <= 30])  # Bad! It will return an error.
