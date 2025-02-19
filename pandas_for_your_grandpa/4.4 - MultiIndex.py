import pandas as pd
import numpy as np

# A MultiIndex, or hierarchical index, is an index that uses multiple values in its keys.

# There are a few different ways to make a MultiIndex from scratch.
# Perhaps the most intuitive way is to use the pd.MultiIndex.from_tuples() constructor,
# passing in a list of tuples.
# We'll do that here to generate a MultiIndex of (store, product) pairs.
store_products = pd.DataFrame(
    data={'Price': [35.25, 45.00, 23.50, 1.95, 29.99, 35.65]},
    index=pd.MultiIndex.from_tuples([
        ('super store', 'basketball'), ('super store', 'football'), ('super store', 'soccerball'),
        ('sports dorks', 'golfball'), ('sports dorks', 'basketball'), ('sports dorks', 'football')],
    names=['store', 'product'])
)

print(store_products)
# #                          Price
# # store        product
# # super store  basketball  35.25
# #              football    45.00
# #              soccerball  23.50
# # sports dorks golfball     1.95
# #              basketball  29.99
# #              football    35.65

# Levels
# It's important to understand that our store_products MultiIndex has two levels.

# 1. Level 0 is the "store" level
# 2. Level 1 is the "product" level
# We could have more but in this example we have two.

# How to remove a MultiIndex
# Use the .reset_index(inplace=True)
# Compare both versions, before and after reset_index:
print(store_products)
#                          Price
# store        product
# super store  basketball  35.25
#              football    45.00
#              soccerball  23.50
# sports dorks golfball     1.95
#              basketball  29.99
#              football    35.65
store_products.reset_index(inplace=True)
print(store_products)
# store     product  Price
# 0   super store  basketball  35.25
# 1   super store    football  45.00
# 2   super store  soccerball  23.50
# 3  sports dorks    golfball   1.95
# 4  sports dorks  basketball  29.99
# 5  sports dorks    football  35.65

# If you want to revert back to MultiIndex, use .set_index()
# passing in a list of column names to be used as the MultiIndex
store_products.set_index(['store', 'product'], inplace=True)
print(store_products)
# Price
# store        product
# super store  basketball  35.25
#              football    45.00
#              soccerball  23.50
# sports dorks golfball     1.95
#              basketball  29.99
#              football    35.65

# Selecting rows from a MultiIndex DataFrame
# Selecting specific rows - Here we're going to select the rows with keys
# sports dorks, golfball and super store, football, we just have to use .loc and pass in a list of the specific tuples:
print(store_products.loc[[('sports dorks', 'golfball'), ('super store', 'football')]])
# store        product
# sports dorks golfball   1.95
# super store  football  45.00

# To get every row from an index key, use .loc and the key
print(store_products.loc[['sports dorks']])
# store        product
# sports dorks golfball     1.95
#              basketball  29.99
#              football    35.65

# By contrast, store_products.loc[['football']] does not return all rows where product equals 'football'.
# store_products.loc[['football']]
# # KeyError: "['football'] not in index"
# That's because DataFrame.loc only scans the first MultiIndex level (in our example, only super store or sports dorks).

# To fetch all rows where product equals 'football', use the DataFrame.xs() method.
print(store_products.xs(key='football', level='product'))
# store
# super store   45.00
# sports dorks  35.65

# If we want to retain both the product and store index keys in the result, use the argument drop_level=False:
print(store_products.xs(key='football', level='product', drop_level=False))
# store        product
# super store  football  45.00
# sports dorks football  35.65

# MultiIndex after groupby aggregate
# Now let's take a look at a groupby aggregate operation since this is a more common way MultiIndexes arise in practice.
# We'll start by building a DataFrame with 7 rows and 4 columns.

df = pd.DataFrame({
    'A': ['foo', 'bar', 'foo', 'bar', 'bar', 'foo', 'foo'],
    'B': [False, True, False, True, True, True, True],
    'C': [2.1, 1.9, 3.6, 4.0, 1.9, 7.8, 2.8],
    'D': [50, 30, 30, 90, 10, 20, 10]
})
print(df)
# A      B    C   D
# 0  foo  False  2.1  50
# 1  bar   True  1.9  30
# 2  foo  False  3.6  30
# 3  bar   True  4.0  90
# 4  bar   True  1.9  10
# 5  foo   True  7.8  20
# 6  foo   True  2.8  10

# Then we'll set stew equal to the following groupby aggregate operation.
stew = df.groupby(by=['A', 'B']).agg({'C': ['sum'], 'D': ['sum', 'mean']})
print(stew)
#               C    D
#             sum  sum       mean
# A   B
# bar True    7.8  130  43.333333
# foo False   5.7   80  40.000000
#     True   10.6   30  15.000000

# In this case, the row index is a MultiIndex
print(stew.index)
# MultiIndex([('bar',  True),
#             ('foo', False),
#             ('foo',  True)],
#            names=['A', 'B'])

# and so is the column index.
print(stew.columns)
# MultiIndex([('C',  'sum'),
#             ('D',  'sum'),
#             ('D', 'mean')],
#            )

# We can use DataFrame.xs() to select all columns representing a sum.
print(stew.xs(
    key='sum',  # Select columns with the key 'sum'
    axis=1,  # Select columns (not rows axis=0)
    level=1,  # Search for the key within level 1 (the **second** level of the MultiIndex, the first is level 0)
    drop_level=False  # Retain the labels in the result
))
#               C    D
#             sum  sum
# A   B
# bar True    7.8  130
# foo False   5.7   80
#     True   10.6   30

# We could select the 'C' column by specifying key='C', level=0
print(stew.xs(key='C', axis=1, level=0, drop_level=False))
#               C
#             sum
# A   B
# bar True    7.8
# foo False   5.7
#     True   10.6

# We could select 'D' columns by specifying key='C', level=0
print(stew.xs(key='D', axis=1, level=0, drop_level=False))
#              D
#            sum       mean
# A   B
# bar True   130  43.333333
# foo False   80  40.000000
#     True    30  15.000000

# There are lots of ways to flatten the columns of a MultiIndex into a regular index.
# Perhaps the easiest is to use the to_flat_index() method. For example,
print(stew.columns.to_flat_index())
# Index([('C', 'sum'), ('D', 'sum'), ('D', 'mean')], dtype='object')

# This returns a generic Index object which behaves similarly to a list of tuples.
# With basic list comprehension, we can convert this to a list of strings
stew_list_strings = ['_'.join(s) for s in stew.columns.to_flat_index()]
print(stew_list_strings)

# ... which we can set equal to stew.columns. This flattens stew's column MultiIndex.
stew.columns = stew_list_strings  # alternative: stew.columns = ['_'.join(s) for s in stew.columns.to_flat_index()]
print(stew)
#            C_sum  D_sum     D_mean
# A   B
# bar True     7.8    130  43.333333
# foo False    5.7     80  40.000000
#     True    10.6     30  15.000000


