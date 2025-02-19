import pandas as pd
import numpy as np

# One of pandas' best features is its ability to represent categorical data using the Categorical type,
# much like the factor data type in R.
# A Categorical takes on a limited, and usually fixed number of possible values ( i.e. categories).

# Setup
# Suppose we have a dataset representing four cars.
# For each car, we have its VIN number, color, and size classification:
# VIN	    color	size
# AX193Q43	red	    standard
# Z11RTV201	blue	mini
# WA4Q3371	red	    standard
# QWP77491	green	extended

# How should we store these data?

# Unique Ids
# Categoricals are not appropriate for storing unique identifiers.
# In the case of our cars dataset, Vin numbers using a plain ole Series of strings.

VINs = pd.Series(['AX193Q43', 'Z11RTV201', 'WA4Q3371', 'QWP77491'], dtype='string')
print(VINs)
# 0     AX193Q43
# 1    Z11RTV201
# 2     WA4Q3371
# 3     QWP77491
# dtype: string

# Unordered Categories
# colors is a classic candidate for categorical data since we have a limited set of colors and
# a single color can be a feature of multiple cars.
colors = pd.Categorical(values=['red', 'blue', 'red', 'green'])
print(colors)
# ['red', 'blue', 'red', 'green']
# Categories (3, object): ['blue', 'green', 'red']

# Note that this is not a Series, but you could make it a Series just by wrapping it in pd.Series(colors).
print(pd.Series(colors))
# 0      red
# 1     blue
# 2      red
# 3    green
# dtype: category
# Categories (3, object): ['blue', 'green', 'red']

# By default, when you build a categorical, pandas sets the categories as the unique, non NaN values in the data.
# To explicitly define the categories, use the categories argument.
# This is especially useful if your collection includes categories not observed in the data.

colors = pd.Categorical(
    values=['red', 'blue', 'red', 'green'],
    categories=['black', 'blue', 'green', 'orange', 'red', 'yellow']
)
print(colors)
# ['red', 'blue', 'red', 'green']
# Categories (6, object): ['black', 'blue', 'green', 'orange', 'red', 'yellow']

# The categories parameter also lets you organize the order in which categories should be displayed,
# which could be handy for things like plots or reports.
# Without specifying the categories parameter, pandas displays them in lexical ( alphabetical) order.
# Alternatively, you can define the categories in a specific order.
# For example, here we specify colors in the order "bright to dark".

colors = pd.Categorical(
    values=['red', 'blue', 'red', 'green'],
    categories=['yellow', 'orange', 'red', 'green', 'blue', 'black']
)
print(colors)
# ['red', 'blue', 'red', 'green']
# Categories (6, object): ['yellow', 'orange', 'red', 'green', 'blue', 'black']

# Ordered Categories
# sizes is similar to colors, but unlike colors, sizes have an inherent order.
# 'mini' is less than 'standard' is less than 'extended'.
# To define an ordered Categorical,
#   - pass the ordered categories into the categories argument and
#   - set ordered=True
sizes = pd.Categorical(
    values=['standard', 'mini', 'standard', 'extended'],
    categories=['mini', 'standard', 'extended'],
    ordered=True
)
print(sizes)
# ['standard', 'mini', 'standard', 'extended']
# Categories (3, object): ['mini' < 'standard' < 'extended']

# With an ordered Categorical, you can do things like compare sizes < 'extended' and get back a boolean array.
print(sizes < 'extended')
# [ True  True  True False]

# Categoricals don't have .loc or .iloc accessors.
# To subset sizes as those less than 'extended', you must use square bracket notation, like indexing a numpy array.
print(sizes[sizes < 'extended'])
# ['standard', 'mini', 'standard']
# Categories (3, object): ['mini' < 'standard' < 'extended']

# Check another example, but subsetting those less than standard.
print(sizes[sizes < 'standard'])
# ['mini']
# Categories (3, object): ['mini' < 'standard' < 'extended']

# Although, you could create a Series with a CategoricalIndex.
sizesSeries = pd.Series(
    data=[0, 1, 2, 3],
    index=pd.CategoricalIndex(sizes)
)
print(sizesSeries)
# standard    0
# mini        1
# standard    2
# extended    3
# dtype: int64

# In which case you could do
print(sizesSeries.loc['mini'])
# 1

# get_dummies()
# Another really cool benefit of using Categoricals is
# that you can one-hot-encode them using pandas' get_dummies() function. For example,
pd.get_dummies(sizes, prefix='size')
print(pd.get_dummies(sizes, prefix='size'))
# size_mini  size_standard  size_extended
# 0      False           True          False
# 1       True          False          False
# 2      False           True          False
# 3      False          False           True
