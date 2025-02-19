import pandas as pd
import numpy as np

# You can use groupby() to partition a DataFrame or Series into groups and
# subsequently aggregate or transform the data in each group.

df = pd.DataFrame({
    'A': ['foo', 'bar', 'foo', 'bar', 'bar', 'foo', 'foo'],
    'B': [False, True, False, True, True, True, True],
    'C': [2.1, 1.9, 3.6, 4.0, 1.9, 7.8, 2.8],
    'D': [50, np.nan, 30, 90, 10, np.nan, 10]
}).convert_dtypes()  # convert_dtypes() converts columns to best possible dtypes and allows for NA values.
                     # Whithout it, 'A' would be type object and 'D' would be type float64.

print(df)
#      A      B    C     D
# 0  foo  False  2.1    50
# 1  bar   True  1.9  <NA>
# 2  foo  False  3.6    30
# 3  bar   True  4.0    90
# 4  bar   True  1.9    10
# 5  foo   True  7.8  <NA>
# 6  foo   True  2.8    10

# ***** groupby() / DataFrameGroupBy / SeriesGroupBy / GroupBy *****
# Every group by operation starts with a call to the groupby() method.
# groupby() exists both as a Series method and as a DataFrame method.

# Perhaps the most important parameter of groupby() is the by argument,
# which tells pandas how to split the DataFrame (or Series) into groups.
# Usually, you'll specify one or more column names here.
# For example, df.groupby(by='A') tells pandas to partition the data based on unique values in column A.

print(df.groupby(by='A'))
# <pandas.core.groupby.generic.DataFrameGroupBy object at 0x12756a8e0>

# In this case, pandas partitions the data into two groups like this:
# |     |  A  |   B   |  C  |   D  |
# |:---:|:---:|:-----:|:---:|:----:|
# |   1 | bar | True  | 1.9 | <NA> |
# |   3 | bar | True  |   4 | 90   |
# |   4 | bar | True  | 1.9 | 10   |
# |-----|-----|-------|-----|------|
# |   0 | foo | False | 2.1 | 50   |
# |   2 | foo | False | 3.6 | 30   |
# |   5 | foo | True  | 7.8 | <NA> |
# |   6 | foo | True  | 2.8 | 10   |

# Alternatively, you could do df.groupby(by=['A', 'B']) to partition the rows based on the set of unique (A, B) pairs.
# In this case, pandas partitions the data into these three groups.
#
# |    |  A  |   B   |  C  |   D  |
# |:--:|:---:|:-----:|:---:|:----:|
# |  1 | bar | True  | 1.9 | <NA> |
# |  3 | bar | True  | 4   | 90   |
# |  4 | bar | True  | 1.9 | 10   |
# |----|-----|-------|-----|------|
# |  0 | foo | False | 2.1 |  50  |
# |  2 | foo | False | 3.6 |  30  |
# |----|-----|-------|-----|------|
# |  5 | foo | True  | 7.8 | <NA> |
# |  6 | foo | True  | 2.8 | 10   |

# The result of calling DataFrame.groupby() is a special type of object called a DataFrameGroupBy,
# and the result of calling Series.groupby() is a SeriesGroupBy object.
# Both are extensions of a generic GroupBy class, so they behave very similarly.

# GroupBy objects have some special features and attributes like .groups
# which returns a dictionary of group-key:list-of-input-rows pairs.
# For example, if we group df by A and B, groups_ab.groups tells us that rows 0 and 2 correspond to the key ('foo', False).
groups_ab = df.groupby(by=['A', 'B'])
print(groups_ab.groups)
# {('bar', True): [1, 3, 4],
#  ('foo', False): [0, 2],
#  ('foo', True): [5, 6]}

# Similarly, .ngroup() tells us the numeric group id associated with each row of the input data.
print(groups_ab.ngroup())
# 0    1
# 1    0
# 2    1
# 3    0
# 4    0
# 5    2
# 6    2
# dtype: int64

# Notice that group ids are ordered by the order of their keys.
# For example, group 0 corresponds to key ('bar', True) because alphabetically 'bar' comes before 'foo',
# but in the original DataFrame, the key ('foo', False) occurs first.

# If you'd rather group ids be ordered by the first occurrence of each key, use groupby(sort=False).
groups_ab = df.groupby(['A', 'B'], sort=False)
print(groups_ab.ngroup())
# 0    0
# 1    1
# 2    0
# 3    1
# 4    1
# 5    2
# 6    2
# dtype: int64

# We can pass a Series into the by argument of groupby(), in which case:
# - the Series values determine the groups and
# - the Series index determines which rows of the DataFrame map to each group

# For example, if we wanted to group the data based on the whole part of the values in column C, we could:
# 1. build a Series with the whole part of the values in column C
wholes = df.C.apply(np.floor)
print(wholes)

# 2. use that Series to partition df into groups
df.groupby(wholes)

# |    |  A  |   B   |  C  |  D   |
# |:--:|:---:|:-----:|:---:|:----:|
# | 1  | bar | True  | 1.9 | <NA> |
# | 4  | bar | True  | 1.9 |  10  |
# |----|-----|-------|-----|------|
# | 0  | foo | False | 2.1 |  50  |
# | 6  | foo | True  | 2.8 |  10  |
# |----|-----|-------|-----|------|
# | 2  | foo | False | 3.6 |  30  |
# |----|-----|-------|-----|------|
# | 3  | bar | True  |  4  |  90  |
# |----|-----|-------|-----|------|
# | 5  | foo | True  | 7.8 | <NA> |

# In this case, the values in the Series get partitioned into five groups.
# Then the index labels of the Series tell pandas how to map the rows of df into those five groups.
# Index 0 goes to group 1, index 1 goes to group 0, index 2 goes to group 2, and so on.

df.groupby(df.C.apply(np.floor))

# ***** groupby + aggregate *****

# We've already seen how to aggregate an entire DataFrame.
# Aggregating a GroupBy object is essentially the same thing,
# where the aggregation applies to each group of data and the results are combined into a DataFrame or Series.

# Let's create a new DataFrame to use as example:
dorfs_militia = pd.DataFrame({
    'dorf': ['hugo', 'angrar', 'hugo', 'patupo', 'patupo', 'angrar', 'cyrgarl'],
    'ranged_kills': [True, False, False, True, False, True, True],
    'kills': [4, 7, 3, 2, 1, 3, 8],
    'days_in_service': [20, 30, 20, 10, 10, 30, 5]
})

# For example, here we group dorfs_militia by column dorf and aggregate the groups taking the sum of column kills,
# so that we know the total kills of each dwarf, no matter the weapon used.
print(dorfs_militia.groupby('dorf', sort=True)['kills'].sum())  # sort=True is default, but I used for education.
# dorf
# angrar     10
# cyrgarl     8
# hugo        7
# patupo      3
# Name: kills, dtype: int64

# Breakdown:
# 1. dorfs_militia.groupby('dorf') creates a DataFrameGroupBy object.
print(dorfs_militia.groupby('dorf'))
# <pandas.core.groupby.generic.DataFrameGroupBy object at 0x000001AA89AF8150>

# 2. Tacking on ['C'] isolates column C, returning a SeriesGroupBy object.
# df.groupby('A')['C']
# # <pandas.core.groupby.generic.SeriesGroupBy object at 0x12758ad30>

# 3. Appending .sum() takes group sums.
# df.groupby('A')['C'].sum()
# # A
# # bar     7.8
# # foo    16.3
# # Name: C, dtype: Float64

# The result is a Series whose index labels are the group keys and whose values are the group sums.
# Keep in mind, DataFrameGroupBy and SeriesGroupBy are both derived from a generic GroupBy class.
# The documentation for GroupBy identifies sum() as one of many available aggregation methods.

# Here's a similar solution, except this time we wrap C into a list.
print(dorfs_militia.groupby('dorf')[['kills']].sum())
#          kills
# dorf
# angrar      10
# cyrgarl      8
# hugo         7
# patupo       3

# In this case, pandas does not convert the DataFrameGroupBy object to a SeriesGroupBy object.
# Hence, the result is a DataFrame of group sums instead of a Series of group sums.
# This is analogous to selecting a column with dorfs_militia['kills'] (which returns a Series) versus
# dorfs_militia[['kills']] (which returns a DataFrame).

# We could replace sum() here with agg() and pass in a method name or function callable.
print(dorfs_militia.groupby('dorf')[['kills']].agg('sum'))
#          kills
# dorf
# angrar      10
# cyrgarl      8
# hugo         7
# patupo       3

# Basically all the rules for DataFrame aggregation are applied here.
# This means you can even do complex operations like get the sum of 'kills' and
# the mean and variance of 'kills' for each group in 'dorf.

print(dorfs_militia.groupby(by='dorf').agg({'kills': ['sum', 'mean', 'var']}))
#         kills
#           sum mean  var
# dorf
# angrar     10  5.0  8.0
# cyrgarl     8  8.0  NaN
# hugo        7  3.5  0.5
# patupo      3  1.5  0.5

# The resulting DataFrame here has something called a MultiIndex for its columns. Similarly,
# dorfs_militia.groupby(['dorf', 'ranged_kills'])[['days_in_service']].mean() returns a DataFrame with a row MultiIndex.
# We'll discuss MultiIndexes later.

# Let's change the df so we can explain a concept.
# Let's get back to the df DataFrame:
print(df)
#      A      B    C     D
# 0  foo  False  2.1    50
# 1  bar   True  1.9  <NA>
# 2  foo  False  3.6    30
# 3  bar   True  4.0    90
# 4  bar   True  1.9    10
# 5  foo   True  7.8  <NA>
# 6  foo   True  2.8    10

# If we group df by B and D, taking the min and max of C, you'll notice that pandas ignores and drops the NaNs inside D.
print(df.groupby(by=['B', 'D']).agg({'C': ['min', 'max']}))
#             C
#           min  max
# B     D
# False 30  3.6  3.6
#       50  2.1  2.1
# True  10  1.9  2.8
#       90  4.0  4.0

# If you want NaNs to be included in the result, set dropna=False within the call to groupby().
print(df.groupby(by=['B', 'D'], dropna=False).agg({'C': ['min', 'max']}))
# C
#             min  max
# B     D
# False 30    3.6  3.6
#       50    2.1  2.1
# True  10    1.9  2.8
#       90    4.0  4.0
#       <NA>  1.9  7.8

# Renaming the output columns
# One trick to rename the output columns of a groupby aggregate operation
# is to pass named tuples into the agg() method where the keywords become the column names.
print(df.groupby(by=['B', 'D'], dropna=False).agg(C_min=('C', 'min'), C_max=('C', 'max')))
#            C_min  C_max
# B     D
# False 30     3.6    3.6
#       50     2.1    2.1
# True  10     1.9    2.8
#       90     4.0    4.0
#       NaN    1.9    7.8

# ***** groupby + transform *****
# In a groupby transform operation, the output object has the same number of rows as the input object.
# For example, suppose we want sort the values in column C of df, but only relative to each group in A.
# We can achieve this with the following groupby transform operation.

print(df)
#      A      B    C     D
# 0  foo  False  2.1    50
# 1  bar   True  1.9  <NA>
# 2  foo  False  3.6    30
# 3  bar   True  4.0    90
# 4  bar   True  1.9    10
# 5  foo   True  7.8  <NA>
# 6  foo   True  2.8    10

print(df.groupby('A')['C'].transform(lambda x: x.sort_values()))

# Breakdown
# 1. df.groupby('A')['C'] groups the data by column A and then isolates column C.
# |    |  A  |   B   |  C  |  D   |    |    |  C  |
# |:--:|:---:|:-----:|:---:|:----:|    |:--:|:---:|
# | 1  | bar | True  | 1.9 | <NA> |    | 1  | 1.9 |
# | 3  | bar | True  |  4  |  90  |    | 3  |  4  |
# | 4  | bar | True  | 1.9 |  10  |    | 4  | 1.9 |
# |----|-----|-------|-----|------| -> |----|-----|
# | 0  | foo | False | 2.1 |  50  |    | 0  | 2.1 |
# | 2  | foo | False | 3.6 |  30  |    | 2  | 3.6 |
# | 5  | foo | True  | 7.8 | <NA> |    | 5  | 7.8 |
# | 6  | foo | True  | 2.8 |  10  |    | 6  | 2.8 |

# 2. .transform(pd.Series.sort_values()) sorts the values in column C, per group.
# |    |  C  |    |    |  C  |    |    |  C  |
# |:--:|:---:|    |:--:|:---:|    |:--:|:---:|
# | 1  | 1.9 |    | 1  | 1.9 |    | 0  | 2.1 |
# | 3  | 4.0 |    | 3  | 1.9 |    | 1  | 1.9 |
# | 4  | 1.9 |    | 4  | 4.0 |    | 2  | 2.8 |
# |----|-----| -> |----|-----| -> | 3  | 1.9 |
# | 0  | 2.1 |    | 0  | 2.1 |    | 4  | 4.0 |
# | 2  | 3.6 |    | 2  | 2.8 |    | 5  | 3.6 |
# | 5  | 7.8 |    | 5  | 3.6 |    | 6  | 7.8 |
# | 6  | 2.8 |    | 6  | 7.8 |

# The result of this operation is a new Series whose index matches the row index of the original DataFrame.
# This is useful, for example, if you wanted to tack this on as a new column of df or
# overwrite the existing values in column C. For example,
df['C_sorted_within_A'] = df.groupby('A')['C'].transform(pd.Series.sort_values)
print(df)
# A      B    C     D  C_sorted_within_A
# 0  foo  False  2.1    50                2.1
# 1  bar   True  1.9  <NA>                1.9
# 2  foo  False  3.6    30                3.6
# 3  bar   True  4.0    90                4.0
# 4  bar   True  1.9    10                1.9
# 5  foo   True  7.8  <NA>                7.8
# 6  foo   True  2.8    10                2.8

# The transform() method takes one primary argument - the function you want to apply.
# In this case, sort_values() isn't a native GroupBy method, so we have to pass it in as a function callable.

# As you probably guessed, if we do the same exact thing, but we wrap 'C' inside a list,
# we get back a DataFrame with essentially the same exact data.
print(df.groupby('A')[['C']].transform(pd.Series.sort_values))
#      C
# 0  2.1
# 1  1.9
# 2  2.8
# 3  1.9
# 4  4.0
# 5  3.6
# 6  7.8

# Let's look at another example where again we group by column A,
# but this time we calculate the mean of columns C and D.
df.groupby('A')[['C', 'D']].transform('mean')
#        C     D
# 0  4.075  30.0
# 1    2.6  50.0
# 2  4.075  30.0
# 3    2.6  50.0
# 4    2.6  50.0
# 5  4.075  30.0
# 6  4.075  30.0

# Breakdown

# 1. Like before, df.groupby('A') creates a DataFrameGroupBy object.
#
# |    |  A  |   B   |  C  |  D   |
# |:--:|:---:|:-----:|:---:|:----:|
# | 1  | bar | True  | 1.9 | <NA> |
# | 3  | bar | True  |  4  |  90  |
# | 4  | bar | True  | 1.9 |  10  |
# |----|-----|-------|-----|------|
# | 0  | foo | False | 2.1 |  50  |
# | 2  | foo | False | 3.6 |  30  |
# | 5  | foo | True  | 7.8 | <NA> |
# | 6  | foo | True  | 2.8 |  10  |

# 2. df.groupby('A')[['C', 'D']] selects columns C and D giving us a slightly different DataFrameGroupBy object.
#
# |    |  A  |   B   |  C  |  D   |    |    |  C  |  D   |
# |:--:|:---:|:-----:|:---:|:----:|    |:--:|:---:|:----:|
# | 1  | bar | True  | 1.9 | <NA> |    | 1  | 1.9 | <NA> |
# | 3  | bar | True  |  4  |  90  |    | 3  |  4  |  90  |
# | 4  | bar | True  | 1.9 |  10  |    | 4  | 1.9 |  10  |
# |----|-----|-------|-----|------| -> |----|-----|------|
# | 0  | foo | False | 2.1 |  50  |    | 0  | 2.1 |  50  |
# | 2  | foo | False | 3.6 |  30  |    | 2  | 3.6 |  30  |
# | 5  | foo | True  | 7.8 | <NA> |    | 5  | 7.8 | <NA> |
# | 6  | foo | True  | 2.8 |  10  |    | 6  | 2.8 |  10  |

# 3. .transform(mean) calculates the mean of C and D within each group.
# However, the resulting means are expanded to match the shape of the input groups.
# |    |  C  |  D   |    |    |   C   |  D   |    |    |   C   |   D  |
# |:--:|:---:|:----:|    |:--:|:-----:|:----:|    |:--:|:-----:|:----:|
# | 1  | 1.9 | <NA> |    | 1  |  2.6  | 50.0 |    | 0  | 4.075 | 30.0 |
# | 3  |  4  |  90  |    | 3  |  2.6  | 50.0 |    | 1  |  2.6  | 50.0 |
# | 4  | 1.9 |  10  |    | 4  |  2.6  | 50.0 |    | 2  | 4.075 | 30.0 |
# |----|-----|------| -> |----|-------|------| -> | 3  |  2.6  | 50.0 |
# | 0  | 2.1 |  50  |    | 0  | 4.075 | 30.0 |    | 4  |  2.6  | 50.0 |
# | 2  | 3.6 |  30  |    | 2  | 4.075 | 30.0 |    | 5  | 4.075 | 30.0 |
# | 5  | 7.8 | <NA> |    | 5  | 4.075 | 30.0 |    | 6  | 4.075 | 30.0 |
# | 6  | 2.8 |  10  |    | 6  | 4.075 | 30.0 |

# Even though mean is an aggregation function, our usage of transform (as opposed to aggregate) tells pandas to expand
# the means into a DataFrame with the same number of rows as df.