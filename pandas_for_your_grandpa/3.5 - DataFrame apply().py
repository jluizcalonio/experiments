import pandas as pd
import numpy as np

df = pd.DataFrame({
    'A': [5.2, 1.7, 9.4],
    'B': [3.9, 4.0, 7.8]
})

print(df)
#      A    B
# 0  5.2  3.9
# 1  1.7  4.0
# 2  9.4  7.8

df.apply(func=np.sum, axis=0)  # axis=0 applies the function on each column
print(df.apply(func=np.sum, axis=0))

df.apply(func=np.sum, axis=1)  # axis=1 applies the function on each row
print(df.apply(func=np.sum, axis=1))

kids = pd.DataFrame({
    'name': pd.Series(['alicia', 'lolli', 'sandy', 'meredith', 'jon'], dtype='string'),
    'age': [9, 12, 6, 13, 7],
    'with_adult': [True, False, False, True, False]
})

print(kids)

# Let's propose a challenge:
# For a kid to be allowed into a haunted house, he/she needs to be at least 12 or under adult supervision
# For tasks like these, .apply() is great.

# Let's start by creating a function called is_allowed that accepts as input age(int) and with_adult(bool):
def is_allowed(age, with_adult):
    return age >= 12 or with_adult  # Returns a boolean: if kid is 12 or older or is with an adult, it will return True

# Let's try to apply this function to this DataFrame
# kids.apply(func=is_allowed, axis=1)  # Axis=1 because we want it to be applied on each row

# This fails because pandas doesn't know which columns to use for the age and
# with_adult parameters of the is_allowed() function.

# It's important to understand that the input to the function is a Series representation of the "current row".
# For example, the Series representation of the first row of kids looks like this
x = kids.iloc[0]
print(x)
# # name          alicia
# # age               9
# # with_adult     True
# # Name: 0, dtype: object

# Passing this result into the is_allowed() function fails for numerous reasons.

# is_allowed(x)  # error: TypeError: is_allowed() missing 1 required positional argument: 'with_adult'

# To overcome this, we create a wrapper function for is_allowed() using lambda as follows. We use lambda as a bridge
# between the original function and the Series input.
kids.apply(lambda x: is_allowed(x.loc['age'], x.loc['with_adult']), axis=1)
print(kids.apply(lambda x: is_allowed(x.loc['age'], x.loc['with_adult']), axis=1))

# Then, we can add another column to the kids DataFrame using the results returned by the .apply method
kids['is_allowed'] = kids.apply(lambda x: is_allowed(x.loc['age'], x.loc['with_adult']), axis=1)

print(kids)
#        name  age  with_adult  is_allowed
# 0    alicia    9        True        True
# 1     lolli   12       False        True
# 2     sandy    6       False       False
# 3  meredith   13        True        True
# 4       jon    7       False       False
