import pandas as pd
import numpy as np

# A DataFrame is a collection of identic-sized Series, all of which share the same index

# How to build a DataFrame
# NOTE: for the below examples, all the DataFrames will have the same structure and content:
#     name  age
# 0   Joao   34
# 1  Ariel   30
# 2  Boris   12

# 1 - Using the DataFrame constructor
df = pd.DataFrame({"name": ["Joao", "Ariel", "Boris"], "age": [34, 30, 12]})
print(df)

# 2 - List of lists
df = pd.DataFrame([
    ["João", 34],
    ["Ariel", 30],
    ["Boris", 12]
], columns=["name", "age"])
print(df)

# *** Some useful methods ***

# df.info
# The method .info reports everything you'd want to know about a DataFrame:
# size, index type and column types.
print(df.info)
# <bound method DataFrame.info of     name  age
# 0   João   34
# 1  Ariel   30
# 2  Boris   12>

# df.shape
# The method .shape tells how many rows and columns a DataFrame has
print(df.shape)
# (3, 2)

# df.axes
# Returns the row and column indexes
print(df.axes)
# [RangeIndex(start=0, stop=3, step=1), Index(['name', 'age'], dtype='object')]

# df.size
# Returns how many elements there are in the DataFrame in total
print(df.size)
# 6

# df.rename
# We can rename the columns with this method
df.rename(columns={"age": "years"}, inplace=True)
print(df)
    # name  years
# 2  Boris     12
# 0   João     34
# 1  Ariel     30

