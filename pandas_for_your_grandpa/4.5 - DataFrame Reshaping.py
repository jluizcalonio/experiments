import pandas as pd
import numpy as np

# Suppose you have DataFrame like this

# |    | row   | col   |   val |
# |---:|:------|:------|------:|
# |  0 | row0  | col1  |    44 |
# |  1 | row1  | col1  |    47 |
# |  2 | row2  | col1  |    64 |
# |  3 | row0  | col0  |    67 |
# |  4 | row1  | col0  |    67 |
# |  5 | row2  | col0  |     9 |

# There's a good chance you'll want to reshape like this
# | row   |   col0 |   col1 |
# |:------|-------:|-------:|
# | row0  |     67 |     44 |
# | row1  |     67 |     47 |
# | row2  |      9 |     64 |

# Here, we converted the data from long format to wide format.
# Some people would say we converted the data from stacked format to unstacked format.
# For better or worse, there are a ton of ways to do this with pandas.
# Perhaps the simplest method is to use the pivot() method of a DataFrame...

# pivot() - long to wide
# Given the following dataframe in long format,
df = pd.DataFrame({
    'row': ['row0', 'row1', 'row2', 'row0', 'row1', 'row2'],
    'col': ['col1', 'col1', 'col1', 'col0', 'col0', 'col0'],
    'val': [44, 47, 64, 67, 67,  9]
})

print(df)
# row   col  val
# 0  row0  col1   44
# 1  row1  col1   47
# 2  row2  col1   64
# 3  row0  col0   67
# 4  row1  col0   67
# 5  row2  col0    9

# We can reshape it to wide format using df.pivot(),
# telling pandas which columns we want to use for the row index, column index, and values.
df_wide = df.pivot(index='row', columns='col', values='val')

print(df_wide)
# col   col0  col1
# row
# row0    67    44
# row1    67    47
# row2     9    64

# Now suppose df had slightly different data..
df = pd.DataFrame({
    'row': ['row0', 'row0', 'row2', 'row2', 'row1', 'row1'],
    'col': ['col1', 'col1', 'col1', 'col0', 'col0', 'col0'],
    'val': [44, 47, 64, 67, 67, 9]
})
print(df)
# #     row   col  val
# # 0  row0  col1   44
# # 1  row0  col1   47
# # 2  row2  col1   64
# # 3  row2  col0   67
# # 4  row1  col0   67
# # 5  row1  col0    9

# This time, df.pivot() generates an error.
# df.pivot(index='row', columns='col', values='val')
# # ValueError: Index contains duplicate entries, cannot reshape

# The error occurs because there are two instances where multiple values in the input map to the same exact position
# in the output, and we haven't told pandas how to deal with that.
# This is where the more general pivot_table() method comes in..

# pivot_table() - long to wide
# pivot_table() works just like pivot(),
# but you can specify an aggregation function to tell Pandas how to deal with multiple values mapping to the same place.

# For example, here we convert df from tall to wide format using pivot_table() with aggfunc=list.
pivotted = df.pivot_table(
    index='row',
    columns='col',
    values='val',
    aggfunc=list
)

# Let's compare:
print(df)
# #     row   col  val
# # 0  row0  col1   44
# # 1  row0  col1   47
# # 2  row2  col1   64
# # 3  row2  col0   67
# # 4  row1  col0   67
# # 5  row1  col0    9

print(pivotted)
# # col      col0      col1
# # row
# # row0      NaN  [44, 47]
# # row1  [67, 9]       NaN
# # row2     [67]      [64]
# Notice that 67 and 9 mapped to the same cell in the output
# because they had the same row and col values in the input. aggfunc tells Pandas how to deal with those values,
# in this case wrapping them into a list.
# Also, note that the combinations (row0, col0) and (row1, col1) didn't exist in df,
# so Pandas fills those entries with NaN by default.

# You're probably not interested in pivoting data just to build lists of values.
# More interestingly, you can use aggregation functions like mean(), sum(), size(), count(),
# or a combination of all of them.

# This works just like doing normal DataFrame aggregation.
# So, for example, to get the count and sum of elements mapping to each cell in the output table,
# use aggfunc=['count', 'sum']. We can also add other functions like list (to list the numbers) and mean.

pivotted = df.pivot_table(index='row', columns='col', values='val', aggfunc=[list, 'count', 'sum', 'mean'])
print(pivotted)

# As you could probably guess, Pandas supports this kind of pivot operation using multiple columns for the row index,
# column index, and values. So if you have input like this
toomuch = pd.DataFrame({
    'row_major': ['A', 'A', 'B', 'A', 'B', 'B'],
    'row_minor': ['x', 'x', 'y', 'y', 'z', 'z'],
    'col_major': ['MAMMAL', 'MAMMAL', 'MAMMAL', 'FISH', 'FISH', 'FISH'],
    'col_minor': ['dog', 'cat', 'dog', 'tuna', 'tuna', 'shark'],
    'val0': [44, 47, 64, 67, 67,  9],
    'val1': [91, 52, 86, 83, 79, 92]
})

print(toomuch)
# #   row_major row_minor col_major col_minor  val0  val1
# # 0         A         x    MAMMAL       dog    44    91
# # 1         A         x    MAMMAL       cat    47    52
# # 2         B         y    MAMMAL       dog    64    86
# # 3         A         y      FISH      tuna    67    83
# # 4         B         z      FISH      tuna    67    79
# # 5         B         z      FISH     shark     9    92

# you can do crazy stuff like this
toomuch_pivot = toomuch.pivot_table(
    index=['row_major', 'row_minor'],
    columns=['col_major', 'col_minor'],
    values=['val0', 'val1'],
    aggfunc=['count', 'sum']
)

print(toomuch_pivot)
# #                     count                                           sum
# #                      val0                   val1                   val0                     val1
# # col_major            FISH      MAMMAL       FISH      MAMMAL       FISH       MAMMAL        FISH       MAMMAL
# # col_minor           shark tuna    cat  dog shark tuna    cat  dog shark  tuna    cat   dog shark  tuna    cat   dog
# # row_major row_minor
# # A         x           NaN  NaN    1.0  1.0   NaN  NaN    1.0  1.0   NaN   NaN   47.0  44.0   NaN   NaN   52.0  91.0
# #           y           NaN  1.0    NaN  NaN   NaN  1.0    NaN  NaN   NaN  67.0    NaN   NaN   NaN  83.0    NaN   NaN
# # B         y           NaN  NaN    NaN  1.0   NaN  NaN    NaN  1.0   NaN   NaN    NaN  64.0   NaN   NaN    NaN  86.0
# #           z           1.0  1.0    NaN  NaN   1.0  1.0    NaN  NaN   9.0  67.0    NaN   NaN  92.0  79.0    NaN   NaN

# melt() - wide to long
# Suppose we have a wide DataFrame like this..
wide = pd.DataFrame({
'test': [1, 2, 3, 4],
    'john': [95, 81, 47, 99],
    'patty': [90, 85, 93, 97]
})
print(wide)
#    test  john  patty
# 0     1    95     90
# 1     2    81     85
# 2     3    47     93
# 3     4    99     97

# and we wanted to reshape it into a long DataFrame like this
#    test student  score
# 0     1    john     95
# 1     2    john     81
# 2     3    john     47
# 3     4    john     99
# 4     1   patty     90
# 5     2   patty     85
# 6     3   patty     93
# 7     4   patty     97

# The tool for the job is melt().
long = wide.melt(
    id_vars='test',
    value_vars=['john', 'patty'],
    var_name='student',
    value_name='score'
)
# The most important parameter here is value_vars - a list of the columns you want to stack In fact,
# that's literally all you need to provide for this function to work
# (although the output isn't very friendly without other information).
long_minimal = wide.melt(
    value_vars=['john', 'patty']
)
print(long_minimal)
#   variable  value
# 0     john     95
# 1     john     81
# 2     john     47
# 3     john     99
# 4    patty     90
# 5    patty     85
# 6    patty     93
# 7    patty     97

# var_name and value_name tell pandas how to name the new variable and value columns,
# and id_vars tells Pandas what other columns from the original DataFrame you want to keep in the result.

# stack()
# If you have a DataFrame of daily stock prices like this
df = pd.DataFrame({
    'ABC': [105.30, 107.17, 101.52],
    'DEF': [40.29, 40.97, 51.00],
    'GHI': [70.05, 64.13, 64.88]
},
    index=pd.DatetimeIndex(['2020-01-01', '2020-01-02', '2020-01-03'])
)

print(df)
# ABC    DEF    GHI
# 2020-01-01  105.30  40.29  70.05
# 2020-01-02  107.17  40.97  64.13
# 2020-01-03  101.52  51.00  64.88

# You can use df.stack() to reshape the DataFrame into a Series, literally stacking the values of ABC, DEF, and GHI
# within each original row index, resulting in a 2-level row MultiIndex.
df_stack = df.stack()

print(df_stack)
# 2020-01-01  ABC    105.30
#             DEF     40.29
#             GHI     70.05
# 2020-01-02  ABC    107.17
#             DEF     40.97
#             GHI     64.13
# 2020-01-03  ABC    101.52
#             DEF     51.00
#             GHI     64.88
# dtype: float64

# Things get a little trickier when df has a column MultiIndex. Consider this DataFrame.
pets = pd.DataFrame(
    data=[[497, 1056, 2047, 3595], [352, 922, 3800, 1048], [217, 2017, 3571, 4521]],
    index=pd.Index(['AL', 'MS', 'LA'], name='state'),
    columns=pd.MultiIndex.from_tuples([
        ('cat', 'persian'), ('cat', 'calico'), ('dog', 'corgie'), ('dog', 'lab'),
    ], names=['type', 'subtype'])
)

print(pets)
# type        cat           dog
# subtype persian calico corgie   lab
# state
# AL          497   1056   2047  3595
# MS          352    922   3800  1048
# LA          217   2017   3571  4521

# stack()'s most important parameter is level.
# It tells Pandas which level(s) from the column index you want to stack into the row index.

# Let's see some examples, keeping in mind that our pets DataFrame has two levels in its column index:
# - type with values dog and cat
# - subtype with values persian, calico, corgie, and lab.

# If we call pets.stack(level='type'), you can see how the first level, type, gets extracted from the column index and
# inserted into the row index, and the data re-aligns itself accordingly
print(pets.stack(level='type'))
# subtype     persian  calico  corgie     lab
# state type
# AL    cat     497.0  1056.0     NaN     NaN
#       dog       NaN     NaN  2047.0  3595.0
# MS    cat     352.0   922.0     NaN     NaN
#       dog       NaN     NaN  3800.0  1048.0
# LA    cat     217.0  2017.0     NaN     NaN
#       dog       NaN     NaN  3571.0  4521.0

# Pretty much the same thing happens when you call stack(level='subtype').
print(pets.stack(level='subtype'))
# type              cat     dog
# state subtype
# AL    calico   1056.0     NaN
#       corgie      NaN  2047.0
#       lab         NaN  3595.0
#       persian   497.0     NaN
# MS    calico    922.0     NaN
#       corgie      NaN  3800.0
#       lab         NaN  1048.0
#       persian   352.0     NaN
# LA    calico   2017.0     NaN
#       corgie      NaN  3571.0
#       lab         NaN  4521.0
#       persian   217.0     NaN

# By default, stack() uses level=-1 which automatically stacks the last column level into the row index.

# levels can also be a list like ['type', 'subtype'] in which case both column levels are stacked into the row index and
# the result is a Series, not a DataFrame.
print(pets.stack(['type', 'subtype']))
# state  type  subtype
# AL     cat   persian     497.0
#              calico     1056.0
#        dog   corgie     2047.0
#              lab        3595.0
# MS     cat   persian     352.0
#              calico      922.0
#        dog   corgie     3800.0
#              lab        1048.0
# LA     cat   persian     217.0
#              calico     2017.0
#        dog   corgie     3571.0
#              lab        4521.0
# dtype: float64

# unstack()
# Just as Pandas provides stack() for stacking column levels into row levels,
# it provides unstack() for unstacking row levels into column levels.

# So, where we have pets.stack(level='type'), we can do almost the inverse operation with .unstack(level='type'),
print(pets.stack(level='type'))
print(pets.stack(level='type').unstack(level='type'))
# subtype     persian  calico  corgie     lab
# state type
# AL    cat     497.0  1056.0     NaN     NaN
#       dog       NaN     NaN  2047.0  3595.0
# MS    cat     352.0   922.0     NaN     NaN
#       dog       NaN     NaN  3800.0  1048.0
# LA    cat     217.0  2017.0     NaN     NaN
#       dog       NaN     NaN  3571.0  4521.0

# subtype persian      calico     corgie         lab
# type        cat dog     cat dog    cat     dog cat     dog
# state
# AL        497.0 NaN  1056.0 NaN    NaN  2047.0 NaN  3595.0
# LA        217.0 NaN  2017.0 NaN    NaN  3571.0 NaN  4521.0
# MS        352.0 NaN   922.0 NaN    NaN  3800.0 NaN  1048.0

# although in this case 'type' becomes the second level of the column index,
# and all the NaNs created by stack() get retained as columns with unstack().
