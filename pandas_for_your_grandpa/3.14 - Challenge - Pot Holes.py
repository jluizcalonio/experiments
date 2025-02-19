import pandas as pd
import numpy as np

# Fed up with your city’s roads, you go around collecting data on potholes in your area.
# Due to an unfortunate ☕ coffee spill, you lost bits and pieces of your data.

potholes = pd.DataFrame({
    'length':[5.1, np.nan, 6.2, 4.3, 6.0, 5.1, 6.5, 4.3, np.nan, np.nan],
    'width':[2.8, 5.8, 6.5, 6.1, 5.8, np.nan, 6.3, 6.1, 5.4, 5.0],
    'depth':[2.6, np.nan, 4.2, 0.8, 2.6, np.nan, 3.9, 4.8, 4.0, np.nan],
    'location':pd.Series(['center', 'north edge', np.nan, 'center', 'north edge', 'center', 'west edge',
                          'west edge', np.nan, np.nan], dtype='string')
})

print(potholes)
#    length  width  depth    location
# 0     5.1    2.8    2.6      center
# 1     NaN    5.8    NaN  north edge
# 2     6.2    6.5    4.2        <NA>
# 3     4.3    6.1    0.8      center
# 4     6.0    5.8    2.6  north edge
# 5     5.1    NaN    NaN      center
# 6     6.5    6.3    3.9   west edge
# 7     4.3    6.1    4.8   west edge
# 8     NaN    5.4    4.0        <NA>
# 9     NaN    5.0    NaN        <NA>

# Given your DataFrame of pothole measurements, discard rows where more than half the values are NaN,
# elsewhere impute NaNs with the average value per column unless the column is non-numeric, in which case use the mode.

# TEACHER'S SOLUTION
# 1. DataFrames have .isnull method that checks if an element is null.
# potholes.isnull() returns a DataFrame with boolean values
print(potholes.isnull())
#    length  width  depth  location
# 0   False  False  False     False
# 1    True  False   True     False
# 2   False  False  False      True
# 3   False  False  False     False
# 4   False  False  False     False
# 5   False   True   True     False
# 6   False  False  False     False
# 7   False  False  False     False
# 8    True  False  False      True
# 9    True  False   True      True

# If we chain that with .sum(axis=1) we get back the sum of True values, i.e. null values, in each row.
# If we compare that to half the number of columns in the DataFrame, it'll tell us which row it needs to drop.
# But before we drop those rows, we should use the data they have to help us fill in NaNs in other locations.
drop_rows = potholes.isnull().sum(axis=1) > potholes.shape[1]/2
print(drop_rows)
# 0    False
# 1    False
# 2    False
# 3    False
# 4    False
# 5    False
# 6    False
# 7    False
# 8    False
# 9     True
# dtype: bool

# 2. Now, potholes.mean returns a Series with the average value excluding NaNs in each numeric column,
# which we can use in conjunction with potholes.fillna to fill in missing values.
potholes.fillna(potholes.mean(), numeric_only=True)  # We use numeric_only to avoid TypeError.
print(potholes)

potholes.location.fillna(potholes.location.mode(), inplace=True)
