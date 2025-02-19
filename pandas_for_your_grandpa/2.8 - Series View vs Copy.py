import pandas as pd
import numpy as np

# Assignment by reference
# ** Series view **
# Let's create the Series x
x = pd.Series(
    data=[1, 2, 3, 4, 5],
    index=[10, 11, 20, 30, 55]
)
print(x)
# Output:
# 10    1
# 11    2
# 20    3
# 30    4
# 55    5

# Now, let's attribute x to y
y = x

y.iloc[0] = 99

# If we modify y, x will be modified too.
print(x)
# Output:
# 10    99
# 11    2
# 20    3
# 30    4
# 55    5

# That happens because pandas doesn't make a copy of x. Instead, it made y a reference to x.
# In other words, the variable y points to the same block of data stored by x.
# This is known as ASSIGNMENT BY REFERENCE. Some people would call y a view of x.

# ** Series Copy **
# To avoid the situation above, we can explicitly set y to be only a copy of x. Use this command:
y = x.copy()

# Now, if we change y, it won't affect x.
y.iloc[1] = 300
print(x)
# Output:
# 10    99
# 11     2 <- It's still 2 in x
# 20     3
# 30     4
# 55     5
# dtype: int64

print(y)
# Output:
# 10     99
# 11    300 <- Obviously, it changed in y
# 20      3
# 30      4
# 55      5
# dtype: int64

# Assignment by reference can be confusing
# In some situations, pandas makes a copy of the variable and assignment by reference doesn't happen
# It's kinda hard to memorize all the situations it happens. It comes with practice, testing, etc
# But keep in mind to always use Series.copy() if you want to modify the data without affecting the other variable,
# since it's safer this way, even though pandas may create a copy in some situations.

# Series.replace()
# Usage: use like a dictionary with old value - new value pair:
zoo = pd.Series(['tiger', 'lion', 'zebra'])
zoo.replace({'tiger': 'elephant', 'lion': 'giraffe'})  # See the old value: new value dictionary pair?

print(zoo)
# Output:
# 0    tiger
# 1     lion
# 2    zebra
# dtype: object
# Note that this doesn't alter the variable, just creates a temporary copy.
# If we want the change to be permanent, use the parameter inplace=True:
zoo.replace({'tiger': 'elephant', 'lion': 'giraffe'}, inplace=True)
print(zoo)
# Output:
# 0    elephant
# 1     giraffe
# 2       zebra
# dtype: object




