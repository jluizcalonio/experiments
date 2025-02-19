import pandas as pd
import numpy as np

# Whenever your friends John and Judy visit you together, y’all have a party 🥳.
# Given a DataFrame with 10 rows representing the next 10 days of your schedule and
# whether John and Judy are scheduled to make an appearance,
# insert a new column called days_til_party that indicates how many days until the next party.

generator = np.random.default_rng(123)
df = pd.DataFrame({
    'john': generator.choice([True, False], size=10, replace=True),
    'judy': generator.choice([True, False], size=10, replace=True)
})
print(df)

# TEACHER'S SOLUTION
# 1. Build a Series that indicates whether each day is a party or not
party = df.john & df.judy
print(party)

# 2. Reverse the Series and calls cumsum, which calculates the cumulative sum of the values keeping in min that True
# is synonymous with the value 1 and Falseis synonymous with the value 0.
# This has the effect of grouping the indexes (or days, in this case) together
grps = party.iloc[::-1].cumsum()

# 3. The next line partitions the data in the party Series based on unique values in groups and
# maps them back to the party Series based on matching index labels
# For example, index labels 6, 7, 8 and 9 are going to be grouped together because they have the value False.
# Then, the cumcount method simply counts the elements in each group, but ascending=False makes it count backwards and
# that gives the days until next party.
df['days_til_party'] = party.groupby(grps).cumcount(ascending=False)

# The only issue is that after the last known party, we really should have NaNs,
# so if we pick out the index of the last known party,
# which we can do with party.loc[party].index[-1], then we can set everything after that index = to NA

df.loc[(party.loc[party].index[-1] + 1):, 'days_til_party'] = pd.NA

print(df)

