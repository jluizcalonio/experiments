import pandas as pd
import numpy as np

# The apply() method
foo = pd.Series([3, 9, 2, 2, 8, 7])

# Imagine you want to apply a complicated function to each element in the series
# For the sake of brevity, let's use this not-so complicated function (but pretend it has a really
# long and complicated code):

def my_func(x):
    return x - 1 if x % 2 == 0 else x + 3

# You can use Series.apply(function) to apply your function to each element of the Series
foo.apply(my_func)

print(foo.apply(my_func))
# Output:
# 0     6
# 1    12
# 2     1
# 3     1
# 4     7
# 5    10
# dtype: int64

# You can also work with apply if you have parameters in your function
def my_func_with_params(x, a=2, b=4):
    return x - a if x % 2 == 0 else x + b

# You can keep or modify the parameters of the function when you use apply
print(foo.apply(my_func_with_params))  # Kept the parameters
# Output:
# 0     7
# 1    13
# 2     0
# 3     0
# 4     6
# 5    11
# dtype: int64

print(foo.apply(my_func_with_params, a=1, b=3))
# Output:
# 0     6
# 1    12
# 2     1
# 3     1
# 4     7
# 5    10
# dtype: int64

# Advantage: The apply method is good because it's easy to use and generalizes well
# Disadvantage: It's slow because it's not vectorized

bigfoo = pd.Series(np.random.randint(low=0, high=9, size=10**7))
print(bigfoo.apply(my_func_with_params))

# Let's compare with using numpy
bigfoo_converted = bigfoo.to_numpy()
test = pd.Series(np.where(bigfoo_converted % 2 == 0, bigfoo_converted - 1, bigfoo_converted + 3))

# Compare the two results (you may need to wait for some seconds)
print(test)  # Faster
print(bigfoo.apply(my_func_with_params, a=1, b=3))  # Slower
