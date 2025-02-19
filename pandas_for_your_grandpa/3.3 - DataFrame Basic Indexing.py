import pandas as pd
import numpy as np

df = pd.DataFrame({
    'shrimp': [10, 20, 30, 40, 50, 60],
    'crab': [5, 10, 15, 20, 25, 30],
    'red fish': [2, 3, 5, 7, 11, 13]
})

print(df)
#    shrimp  crab  red fish
# 0      10     5         2
# 1      20    10         3
# 2      30    15         5
# 3      40    20         7
# 4      50    25        11
# 5      60    30        13

print(df['shrimp'])  # or print(df.shrimp) you can't use it if the column name has space
# 0    10
# 1    20
# 2    30
# 3    40
# 4    50
# 5    60
# Name: shrimp, dtype: int64

print(df[['shrimp', 'crab']])  # You get a data frame object which is a copy of the original data frame
#    shrimp  crab
# 0      10     5
# 1      20    10
# 2      30    15
# 3      40    20
# 4      50    25
# 5      60    30

# ***** .iloc *****
print(df.iloc[[0, 2, 4]])
#    shrimp  crab  red fish
# 0      10     5         2
# 2      30    15         5
# 4      50    25        11

# Same as above:
print(df.iloc[0:5:2])  # This returns indexes 0 to 5 exclusive (that means, until index 4), stepping by 2

# If you specify only one position, you get as result a Series:
print(df.iloc[1])
# shrimp      20
# crab        10
# red fish     3
# Name: 1, dtype: int64

# If you want a one-row DataFrame, you need to wrap this inside a list:
print(df.iloc[[1]])
#    shrimp  crab  red fish
# 1      20    10         3

print(df.iloc[:, [0, 1]])  # "Give me every row of the DataFrame, but only columns 0 and 1"
#    shrimp  crab
# 0      10     5
# 1      20    10
# 2      30    15
# 3      40    20
# 4      50    25
# 5      60    30

print(df.iloc[[0, 1], [1, 2]])  # "Give me rows 0 and 2, and only columns 1 and 2"
#    crab  red fish
# 0     5         2
# 1    10         3

# ***** .loc *****
# To make the distinction between iloc and loc more clear, let's replace the original index with the following:
df.index = ['a', 'b', 'c', 'd', 'e', 'f']

print(df.loc[['b', 'e']])  # Prints the rows with index labels 'b' and 'e'
#    shrimp  crab  red fish
# b      20    10         3
# e      50    25        11

print(df.loc[['a', 'c', 'f'], ['crab', 'shrimp']])  # Prints the rows with index labels 'a', 'c' and 'f'; and
                                                    # columns 'crab' and 'shrimp'
#    crab  shrimp
# a     5      10
# c    15      30
# f    30      60

print(df.loc['b':'e', ['crab']])  # Prints every row from b to e (inclusive), for the column 'crab'
#    crab
# b    10
# c    15
# d    20
# e    25

# ***** .get_loc() *****
# df.index = [[1, 2, 3, 4, 5, 6]]
# Since you can't do slice indexing with integers when you have string indexes, you have to use a workaround for this
# print(df.loc[:3, ['crab']])  # Produces an error

# Use this instead:
print(df.iloc[:3, [df.columns.get_loc(c) for c in ['shrimp', 'red fish']]])
#    shrimp  red fish
# a      10         2
# b      20         3
# c      30         5

# Why does it work? Let's break it down.
# Let's look at it again:
print(df.iloc[:3, [df.columns.get_loc(c) for c in ['shrimp', 'red fish']]])
# First, we have to use df.iloc so it gets the indexes by position
# Then, we wrap the next section in a list
# In this list, we use df.columns. It returns the column index of the DataFrame
print(df.columns)
# Index(['shrimp', 'crab', 'red fish'], dtype='object')
# df.columns.get_loc(c)
# Then, we chain that with the get_loc() method, which returns the positional index of a column
# given its name.
# Now we combine that chain with a list comprehension so we convert a list of column names
# to a positional one
# df.columns.get_loc(c) for c in ['shimp', 'red fish']

# ***** Boolean indexing *****
mask = df.shrimp > 40  # Creates a boolean Series where it returns True for every row where shrimp is more than 40
print(mask)
# a    False
# b    False
# c    False
# d    False
# e     True
# f     True
# Name: shrimp, dtype: bool

print(df.loc[mask])  # Here it prints only the rows where shrimp is more than 40
#    shrimp  crab  red fish
# e      50    25        11
# f      60    30        13

# More commonly, you will see it as a one-liner like this:
print(df.loc[df.shrimp > 40])
#    shrimp  crab  red fish
# e      50    25        11
# f      60    30        13

# You can combine logical conditions to create more intricate filters. Check the example:
# Print only the rows where shrimp is less than 30 and crab is not (~) divisible by then.
print(df.loc[(df.shrimp < 30) & ~(df.crab % 10 == 0)])
#   shrimp  crab  red fish
# a      10     5         2
