import pandas as pd
import numpy as np

# Inserting a new column in a DataFrame
df = pd.DataFrame({
    'specimens': [10, 5, 3, 2, 12],
    'animal': ['fox', 'fox', 'rabbit', 'hound', 'rabbit']
})

# You can add a list, Series, numpy array or a scalar.
df['color'] = ['red', 'white', 'white', 'black', 'gray']  # Note you can't use dot notation to create a new column.
df['place'] = pd.Series(['forest A', 'tundra B', 'my house', 'my house', 'lab A'])
df['expenses/each'] = [10, 12, 5, 11, 5]
print(df)
#    specimens  animal  color     place
# 0         10     fox    red  forest A
# 1          2     fox  white  tundra B
# 2          3  rabbit  white  my house
# 3          2   hound  black  my house
# 4         12  rabbit   gray     lab A

# You can combine columns to create a new column.
df['expenses/total'] = df.specimens * df['expenses/each']
print(df)
#    specimens  animal  color     place  expenses/each  expenses/total
# 0         10     fox    red  forest A             10             100
# 1          5     fox  white  tundra B             12              60
# 2          3  rabbit  white  my house              5              15
# 3          2   hound  black  my house             11              22
# 4         12  rabbit   gray     lab A              5              60

# Updating a column using boolean condition
df.loc[df.color == 'white', 'is_white?'] = 'yes'
df.loc[df.color != 'white', 'is_white?'] = 'no'
print(df)
#    specimens  animal  color     place  expenses/each  expenses/total is_white?
# 0         10     fox    red  forest A             10             100        no
# 1          5     fox  white  tundra B             12              60       yes
# 2          3  rabbit  white  my house              5              15       yes
# 3          2   hound  black  my house             11              22        no
# 4         12  rabbit   gray     lab A              5              60        no

# Deleting columns
df.drop(columns='is_white?', inplace=True)  # We use inplace=True to modify df.
df.drop(columns=['expenses/each', 'expenses/total'], inplace=True)  # We can delete multiple columns
print(df)
#    specimens  animal  color     place
# 0         10     fox    red  forest A
# 1          5     fox  white  tundra B
# 2          3  rabbit  white  my house
# 3          2   hound  black  my house
# 4         12  rabbit   gray     lab A
