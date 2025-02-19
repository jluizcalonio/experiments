import pandas as pd
import numpy as np

# Adding missing values to your series
roux = pd.Series([1, 2, 3])

roux.loc[1] = np.nan  # It will turn the dtybe to float64, all the elements will become float
print(roux)

roux = pd.Series([1, 2, 3], dtype="Int64")
roux.loc[1] = np.nan  # This time, it will remain an Int64 Series, because the dtype is specified. All elements
# remain integers (except for the second one that turns into <NA> (same as None)).
print(roux)

roux.loc[1] = pd.NA  # It also works
roux.loc[2] = None  # Same as above but for the 3rd element.

gumbo = pd.Series(["a", "b", "c"])
print(gumbo)  # Note the dtype: object. This is bad because it means the values are stored in a random place
# in your computer's memory and the Series is not homogeneous. Note the next line:
gumbo = pd.Series(["a", "b", "c"], dtype="string")
print(gumbo)  # Note the dtype: string

# Identifying NaN values and non-NaN values
x = pd.Series([1, 2, pd.NA, 4], dtype="Int64")
print(x)
print(pd.isna(x))  # Use this to return a boolean series where True is a NaN value and False isn't.
print(pd.notna(x))  # Use this to return a boolean series where True is NOT a NaN value and False isn't.

# Replacing NaN values with another value
x.fillna(0)  # Note that this is a modified copy of x. It doesn't modify x:
print(x.fillna(0))  # The second element is printed as 0 but isn't 0.
print(x)  # Note that x is the same as has always been.

x.fillna(0, inplace=True)  # Do this if you want the changes to stick.
print(x)
# Output:
# 0    1
# 1    2
# 2    0
# 3    4
# dtype: Int64

# Boolean indexing with NaN
goo = pd.Series([10, 20, 30, 40])
choo = pd.Series([True, False, pd.NA, True], dtype="boolean")  # Note that you have to specify the dtype, otherwise
# it will be a dtype: object and it will produce an error
print(goo.loc[choo])  # NaN is essentially ignored. It will print only the values whose indexes match the
# ones from the choo Series that are True.

# Trying to create choo without specifying the dtype as boolean
choo = pd.Series([True, False, pd.NA, True])
print(goo.loc[choo])  # ValueError: Cannot mask with non-boolean array containing NA / NaN values

# Also, keep in mind the negation of NaN is still NaN. So even if we use the following command, the NaN
# will continue to be treated as NaN.
choo = pd.Series([True, False, pd.NA, True], dtype="boolean")
print(goo.loc[~choo])
# Output:
# 1    20
# dtype: int64


