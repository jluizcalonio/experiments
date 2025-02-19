import pandas as pd
import numpy as np
import datetime as dt

# *** datetime module ***
# dt.datetime(2024, 17, 1)
print(dt.datetime(2024, 1, 17))
# 2024-01-17 00:00:00

# datetime not aware of time zones
dtnaive = dt.datetime(2020, 1, 1, 8, 15, 20)
print(dtnaive)
# 2020-01-01 08:15:20

dtnaive2 = dt.datetime.strptime('5/19/2023 8AM', '%m/%d/%Y %I%p')
print(dtnaive2)
# 2023-05-19 08:00:00
# Check datetime docs for some suggestions on how to use .strptime

# datetime aware of time zones
dtaware = dt.datetime.fromisoformat('2021-11-02 12:00:00-05:00')
print(dtaware)
# dtaware_error = dt.datetime.fromisoformat('2021/11/02 12:00:00-05:00')
# print(dtaware_error)
# ValueError: Invalid isoformat string: '2021/11/02 12:00:00-05:00'

from zoneinfo import ZoneInfo
# Check list of ZoneInfo time zones:
# https://en.wikipedia.org/wiki/List_of_tz_database_time_zones
dtaware2 = dt.datetime.strptime('1/17/2024 12PM', '%m/%d/%Y %I%p').replace(tzinfo=ZoneInfo('America/Sao_Paulo'))
print(dtaware2)
# 2024-01-17 12:00:00-03:00

# Let's add 24 hours to dtnaive
print(dtnaive)
print(dtnaive + dt.timedelta(hours=24))

print(dtaware)
print(dtaware + dt.timedelta(hours=24))

print(dtaware2)
print(dtaware2 + dt.timedelta(hours=24))

# If you want your day times to be daylight saving aware, make sure to use local time zones and not utc.

# *** NumPy datetimes ***
np_time = np.datetime64('2005-02-25T03:30')
print(np_time)
# 2005-02-25T03:30

# If you want an array of datetimes:
np_time_array = np.array(['2005-02-25T03:56:03.172', '2006-03-26T12:30'], dtype='datetime64')
print(np_time_array)
# ['2005-02-25T03:56:03.172' '2006-03-26T12:30:00.000']

# We can add integers to our times, because datetime64 is actually a wrapper for n64. Compare:
print(np_time)
print(np_time + 1)
# 2005-02-25T03:30
# 2005-02-25T03:31

print(np_time_array)
print(np_time_array + 1)
# ['2005-02-25T03:56:03.172' '2006-03-26T12:30:00.000']
# ['2005-02-25T03:56:03.173' '2006-03-26T12:30:00.001']

# We can verify the associated unit for the variables we created with np.datetime
# These units will determine what element will be modified when we add or subtract any value.
# Check the examples:
print(np.dtype(np_time))
# datetime64[m] | [m] stands for minute. This means that if we add 1 to it, it will advance one minute.

print(np.dtype(np_time_array[0]))
# datetime64[ms] | [ms] stands for millisecond. This means that if we add 1 to it, it will advance one millisecond.
# We can't print the dtype of whole array because it will return an error.

# We can explicitly set the unit according to what we want.
np_time = np.datetime64('2005-02-25T03:30', 's')  # In this case, I set it to seconds.
print(np.dtype(np_time))
# datetime64[s]

# That means if we add to or subtract from this variable, only the seconds will be modified:
print(np_time)
print(np_time + 1)
# 2005-02-25T03:30:00
# 2005-02-25T03:30:01

# We can also set the unit using dtype='datetime64[D]', in this example, we set it to days
np_days_array = np.array(['2023-01-01T10:25', '2024-09-10'], dtype='datetime64[D]')
print(np_days_array)
print(np_days_array + 1)
# ['2023-01-01' '2024-09-10']
# ['2023-01-02' '2024-09-11']

# NaT - Not a Time
# NaT is used to represent missing or invalid values in the context of datetime
np_time_array2 = np.array(['2020-01-22', 'NaT', '2021-01-23'], dtype='datetime64')
print(np_time_array2)

# *** Pandas timestamps ***
pandas_timestamp = pd.to_datetime('2020-03-01')
print(pandas_timestamp)
# 2020-03-01 00:00:00

# Time zone aware timestamps
timezone_aware = pd.to_datetime('March 8, 2001 3PM').tz_localize('America/Los_Angeles')
print(timezone_aware)
# 2001-03-08 15:00:00-08:00
# Notice pandas automatically interpreted our string

# But we can be explicit about it:
explicit_format_time = pd.to_datetime('September 10, 2022 5PM', format='%B %d, %Y %I%p')
print(explicit_format_time)
# 2022-09-10 17:00:00

# Back to time zones... The time zone information is stored in .tz attribute:
print(timezone_aware.tz)
# America/Los_Angeles

# If you want to convert time zones, just use .tz_convert. Compare the two timestamps below:
print(timezone_aware)
print(timezone_aware.tz_convert('Europe/London'))
# 2001-03-08 15:00:00-08:00
# 2001-03-08 23:00:00+00:00

# If we pass a list of datetime strings into the to_daytime function, we get back a daytime index that we can use
# as the index of a Series or DataFrame.
list_of_datetime = pd.to_datetime(['2023-09-11', pd.NA, '2020-01-01'])
print(list_of_datetime)
# DatetimeIndex(['2023-09-11', 'NaT', '2020-01-01'], dtype='datetime64[ns]', freq=None)

# If we wrap that with pd.Series. we get back a Series of datetime64
print(pd.Series(pd.to_datetime(['2023-09-11', pd.NA, '2020-01-01'])))
# 0   2023-09-11
# 1          NaT
# 2   2020-01-01
# dtype: datetime64[ns]  # [ns] stands for nanoseconds, the default unit pandas uses.

# Adding or subtracting time from a Series of datetime:
# 1. Assign the Series to a variable.
datetime_series = pd.Series(pd.to_datetime(['2023-09-11', pd.NA, '2020-01-01']))
# 2. Use pd.Timedelta. Set the value and the letter representing the unit of time you want to modify.
datetime_series_modified = datetime_series + pd.Timedelta(value=12, unit='H')  # In this case, we want to add 12 hours
# Let's compare the original with the modified Series
print(datetime_series)
print(datetime_series_modified)
# 0   2023-09-11
# 1          NaT
# 2   2020-01-01
# dtype: datetime64[ns]

# 0   2023-09-11 12:00:00
# 1                   NaT
# 2   2020-01-01 12:00:00
# dtype: datetime64[ns]

# Build a sequence of datetimes based on a fixed interval. Use pd.date_range
date_range_series = pd.date_range('2020-03-08', periods=10, freq='12H')
print(date_range_series)
# DatetimeIndex(['2020-03-08 00:00:00', '2020-03-08 12:00:00',
#                '2020-03-09 00:00:00', '2020-03-09 12:00:00',
#                '2020-03-10 00:00:00', '2020-03-10 12:00:00',
#                '2020-03-11 00:00:00', '2020-03-11 12:00:00',
#                '2020-03-12 00:00:00', '2020-03-12 12:00:00'],
#               dtype='datetime64[ns]', freq='12H')

# Let's try another example
date_range_series_denver = pd.date_range('2020-03-08', periods=10, freq='12H', tz='America/Denver')
print(date_range_series_denver)
# DatetimeIndex(['2020-03-08 00:00:00-07:00', '2020-03-08 13:00:00-06:00',
#                '2020-03-09 01:00:00-06:00', '2020-03-09 13:00:00-06:00',
#                '2020-03-10 01:00:00-06:00', '2020-03-10 13:00:00-06:00',
#                '2020-03-11 01:00:00-06:00', '2020-03-11 13:00:00-06:00',
#                '2020-03-12 01:00:00-06:00', '2020-03-12 13:00:00-06:00'],
#               dtype='datetime64[ns, America/Denver]', freq='12H')
# In this case, it was a bit different because daylight saving time started at 2am, on March 8th 2020
# meaning the clock on Denver went from 1:59am to 3am, basically skipping the whole 2 o'clock hour

# Let's use this as the index of a Series of stock prices
foostock = pd.Series(
    data=np.round(np.random.normal(size=10), 2),
    index=pd.date_range('2020-03-08', periods=10, freq='12H', tz='America/Denver')
)
print(foostock)
# The output will be different each time because it's random (np.random.normal)
# 2020-03-08 00:00:00-07:00    0.60
# 2020-03-08 13:00:00-06:00    2.01
# 2020-03-09 01:00:00-06:00   -0.57
# 2020-03-09 13:00:00-06:00   -1.01
# 2020-03-10 01:00:00-06:00    0.08
# 2020-03-10 13:00:00-06:00   -0.40
# 2020-03-11 01:00:00-06:00   -0.26
# 2020-03-11 13:00:00-06:00   -0.97
# 2020-03-12 01:00:00-06:00   -0.39
# 2020-03-12 13:00:00-06:00   -2.41
# Freq: 12H, dtype: float64

# One of the neat things about this datetime index is that we can index this Series in some simple but powerful ways.
# If we want to get back the records that happen on March 9th, we can type this command:
# foostock.loc['2020-03-09']
print(foostock.loc['2020-03-09'])
# The output will be different each time because it's random
# 2020-03-09 01:00:00-06:00   -0.46
# 2020-03-09 13:00:00-06:00    0.23
# Freq: 12H, dtype: float64

# We can get back every record that happened in March with foostock.loc['2020-03']
print(foostock.loc['2020-03'])
# The output will be different each time because it's random
# 2020-03-08 00:00:00-07:00    1.15
# 2020-03-08 13:00:00-06:00    1.02
# 2020-03-09 01:00:00-06:00    0.46
# 2020-03-09 13:00:00-06:00    1.06
# 2020-03-10 01:00:00-06:00   -2.04
# 2020-03-10 13:00:00-06:00    0.20
# 2020-03-11 01:00:00-06:00    2.81
# 2020-03-11 13:00:00-06:00   -1.56
# 2020-03-12 01:00:00-06:00    0.15
# 2020-03-12 13:00:00-06:00   -0.83
# Freq: 12H, dtype: float64

# If we passed in a particular timestamp, we could pick out a single value from the Series, like from this day:
# foostock.loc[pd.to_datetime('2020-03-09 1:00:00').tz_localize('America/Denver')]
print(foostock.loc[pd.to_datetime('2020-03-09 1:00:00').tz_localize('America/Denver')])
# Since the number is random because the foostock Series is random itself, take a look at the Series and check
# if the number is the same on the same day and hour

# We could even select a slice of values, like this
# foostock.loc['2020-03-09':'2020-03-10']
print(foostock.loc['2020-03-09':'2020-03-10'])
# The output will be different each time because it's random
# 2020-03-09 01:00:00-06:00   -0.19
# 2020-03-09 13:00:00-06:00   -1.10
# 2020-03-10 01:00:00-06:00    1.43
# 2020-03-10 13:00:00-06:00    1.04
# Freq: 12H, dtype: float64