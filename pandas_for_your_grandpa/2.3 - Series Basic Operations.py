import pandas as pd
import numpy as np

x = pd.Series([1, 2, 3, 4])
print("Series x")
print(x)

# When you add a scalar, pandas adds it to all the elements
x = x + 1
print("Series x + 1")
print(x)

# Index alignment
# When you add a series to another, pandas adds it only to the elements that have the same index.
# This is called index alignment.
# Since Series y below has only one element and has an automatically attributed index 0,
# pandas will only add it to the element in the first Series (x) that has index 0
y = pd.Series(1)
print("Series x + Series y")
print(x + y)  # The result is that only the first element will be added to and the result will return NaN

# Now, let's create the series again, set all the indexes to zero and see how Series y
# is added to all the elements
x = pd.Series([1, 2, 3, 4], index=[0, 0, 0, 0])
print("Series x + Series y, but Series x indexes are all 0.")
print(x + y)  # Now, all the elements will be added to and there will be no NaN

# The same logic seen here can be applied to all other math operations: subtraction (-),
# multiplication (*) and division (/).

# Math operation by position
# If you want to add element wise by position, you have to convert to numpy and then convert back to pd.Series
# Let's create other Series for this example
A = pd.Series([1, 2, 3, 4], index=[3, 2, 1, 0])
B = pd.Series([10, 20, 30, 40])
print(A + B)  # The addition will occur following the index label (index alignment) and not the position.
# Not what we want.
# Output:
# 0    14  => 4 (Series A, index 0) + 10 (Series B, index 0) and so on with the other elements...
# 1    23
# 2    32
# 3    41

# Now let's try converting both Series to numpy arrays and adding them
print(A.to_numpy() + B.to_numpy())
# Output: [11 22 33 44]  # Note that the addition occurred based on the positions

# We have to convert it back to a pandas Series, otherwise it will be a numpy array
# We can do this whole operation in only one line, instead of converting to numpy first and then
# converting back to a Series:
print(pd.Series(A.to_numpy() + B.to_numpy()))

# Alternatively, we can add a pandas series to a numpy array, it will perform the operation
# based on position and will maintain the indexes. This operation is essentially the same as the one above,
# except it retains the indexes we set when we created Series A (index=[3, 2, 1, 0)
print(A + B.to_numpy())
# Output:
# 3    11
# 2    22
# 1    33
# 0    44

# Avoiding NaN results with differing indexes
# Let's create two Series p and q
p = pd.Series([1, 2, 3, 4])
q = pd.Series([10, 20])
# If we add both, we'll get NaN results for elements 3 and 4, because their indexes are not present in
# series q. We can avoid this with this command:
p.loc[q.index] += q
print(p)
# Output:
# 0    11
# 1    22
# 2     3
# 3     4
# Here we can see that, even though q doesn't have all the indexes of p, we could perform the addition
# between elements that had the same indexes, and the ones that didn't have, simply remained the same.
# Breaking down the command:
# p.loc[q.index] here we pick out the elements of p we want to work on. It's the same as typing
# p.loc[0, 1], since q only has these indexes.
# += q with this command, we add the q elements.
