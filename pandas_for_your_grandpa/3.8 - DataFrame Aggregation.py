import pandas as pd
import numpy as np

# .agg() method lets you aggregrate the rows of a DataFrame to calculate summary statitics.
# For example, given the following DataFrame,

df = pd.DataFrame({
    'x': [3.1, 5.5, 9.2, 1.7, 1.2, 8.3, 2.6],
    'y': [1.4, np.nan, 5.0, 5.8, 9.0, np.nan, 9.2]
})

print(df)
#      x    y
# 0  3.1  1.4
# 1  5.5  NaN
# 2  9.2  5.0
# 3  1.7  5.8
# 4  1.2  9.0
# 5  8.3  NaN
# 6  2.6  9.2

# We can calculate the sum of each column using df.agg('sum').
print(df.agg('sum'))
# x    31.6
# y    30.4
# dtype: float64

# Or we could pass in a function callabe, like np.sum.
print(df.agg(np.sum))

# Aggregation is intended to be used with a special class of functions that input a Series of values and
# reduces them down to a single value, or at least fewer values than the input.
# These include functions like sum(), mean() , min(), and max().

# By contrast, transformation functions like sort(), fillna(), and round() input a Series of values and
# return another Series the same length as the input.

# When you pass a string into df.agg() like df.agg('foofunc'), pandas
# 1. first looks for a DataFrame method called 'foofunc'. If it can't find anything, it
# 2. then checks for a numpy function called 'foofunc'. If it still can't find 'foofunc', it
# 3. then raises an error.

# If you defined your own function named 'foofunc', you can use it with df.agg(),
# but you have to pass it in as a callable.

def foofunc(x):
    return x.iloc[1]

# df.agg(foofunc)    # good
# df.agg('foofunc')  # bad

print(df.agg(foofunc))
# x    5.5
# y    NaN
# dtype: float64

# The result of df.agg('sum') was a 2-element Series with the sum of each column.
# To return the result as a DataFrame, wrap the aggregation function inside a list.

# produces a Series
df.agg('sum')
# x    31.6
# y    30.4
# dtype: float64

# produces a DataFrame
df.agg(['sum'])
#         x     y
# sum  31.6  30.4

# You can do that with custom functions, too.
# Compare:
print(df.agg(foofunc))
# x    5.5
# y    NaN
# dtype: float64

new_df = df.agg([foofunc])
print(new_df)
#            x   y
# foofunc  5.5 NaN

# Using a list, we can aggregate the data using multiple functions.
# For example, to get the sum and mean of each column,
print(df.agg(['sum', 'mean']))
#               x      y
# sum   31.600000  30.40
# mean   4.514286   6.08

# To calculate the sum and mean of column x, and the min and max of column y,
# we can use a dictionary of column:list-of-functions pairs to tell pandas
# exactly what functions to apply to each column.
print(df.agg({'x': ['sum', 'mean'], 'y': ['min', 'max']}))
#               x    y
# sum   31.600000  NaN
# mean   4.514286  NaN
# min         NaN  1.4
# max         NaN  9.2

# DataFrame.agg() includes an axis argument.
# By default, it's set to 0 which tells pandas to aggregate the DataFrame's rows.
# This means an operation like df.agg('min') calculates column mins.
print(df.agg('min'))
# x    1.2
# y    1.4
# dtype: float64

# By contrast, df.agg('min', axis=1) aggregates the DataFrame's columns, calculating row mins.
print(df.agg('min', axis=1))
# 0    1.4
# 1    5.5
# 2    5.0
# 3    1.7
# 4    1.2
# 5    8.3
# 6    2.6
# dtype: float64

# DataFrame.agg() also includes *args and **kwargs parameters which can be used to pass constants
# into the aggregation function(s).
# For example, if you define some custom function like nth_value() that returns the nth value of a Series,
def nth_value(x, n):
    return x.iloc[n]

# you could aggregate df, selecting the 3rd value in each column as follows.
print(df.agg(nth_value, n=3))
# x    1.7
# y    5.8
# dtype: float64

# For simple functions like this, you'll often see people build them on the fly using lambda.
print(df.agg(func=lambda x, n: x.iloc[n], n=3))
# x    1.7
# y    5.8
# dtype: float64
