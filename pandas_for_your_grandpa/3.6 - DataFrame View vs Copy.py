import pandas as pd
import numpy as np

df = pd.DataFrame({
    'x': [1, 2, 3],
    'y': [10, 20, 30]
})

# print(df)

v1 = df['x']


v1.iloc[0] = 999
print(v1)

v2 = df['y'] + 1
print(v2)

v2.iloc[0] = 0  # It doesn't change the DataFrame

v1 = df.iloc[[0, 1]]
v2 = df.iloc[:2]
print(v1)
#      x   y
# 0  999  10
# 1    2  20

print(v2)
#      x   y
# 0  999  10
# 1    2  20

v1.iloc[1] = 111
print(v1)   # df us unchanged because it was only a copy, it doesn't affect the original df.

v2.iloc[1] = 222  # On the other hand, if we modify v2, also changes, since v1 is just a view of referebce
print(df)

v2 = df.iloc[:2].copy()
print(v2)

