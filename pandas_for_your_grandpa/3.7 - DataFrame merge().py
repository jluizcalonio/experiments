import pandas as pd
import numpy as np

# To study this method, let's create two DataFrames:
# pets: one row per pet. The index represents each pet_id
# visits one row per visit. The index represents each visit_id

pets = pd.DataFrame(
    data={
        'name': ['Mr. Snuggles', 'Honey Chew Chew', 'Professor', 'Chairman Meow', 'Neighbelline'],
        'type': ['cat', 'dog', 'dog', 'cat', 'horse']
    },
    index=[71, 42, 11, 98, 42]
)

visits = pd.DataFrame(
    data={
        'pet_id': [42, 31, 71, 42, 98, 42],
        'date': ['2019-03-15', '2019-03-15', '2019-04-05', '2019-04-06', '2019-04-12', '2019-04-12']
    }
)


print(pets)
#                name   type
# 71     Mr. Snuggles    cat
# 42  Honey Chew Chew    dog
# 11        Professor    dog
# 98    Chairman Meow    cat
# 42     Neighbelline  horse

print(visits)
#    pet_id        date
# 0      42  2019-03-15
# 1      31  2019-03-15
# 2      71  2019-04-05
# 3      42  2019-04-06
# 4      98  2019-04-12
# 5      42  2019-04-12

# The .merge method has four types of join: left, right, inner or outer. Default: inner
# The join type determines what keys are going to be shown in the result.

# ***** INNER JOIN *****
# Only includes keys that exist in both the left and right tables.
# A single key can appear multiple times in the result if it appears multiple times in one of the input tables.
pets_visits_inner = pd.merge(left=pets, right=visits, how='inner', left_index=True, right_on='pet_id')
print(pets_visits_inner)
#               name   type  pet_id        date
# 2     Mr. Snuggles    cat      71  2019-04-05
# 0  Honey Chew Chew    dog      42  2019-03-15
# 3  Honey Chew Chew    dog      42  2019-04-06
# 5  Honey Chew Chew    dog      42  2019-04-12
# 0     Neighbelline  horse      42  2019-03-15
# 3     Neighbelline  horse      42  2019-04-06
# 5     Neighbelline  horse      42  2019-04-12
# 4    Chairman Meow    cat      98  2019-04-12

# Notice:
# 1. pet_id 11 is excluded because it only exists in the pets table and pet_id 31 is excluded
# because it only exists in the visits table.
# 2. pet_id 42 occurs six times in result because it occurred three times in the visits table,
# each of which matched two occurrences in the pets table.

# When your DataFrame's row index has some specific meaning (kind of like ours), it's a good practice to give it a name.
# Here we rename the row index of pets to pet_id.
pets.index.rename('pet_id', inplace=True)
print(pets)

# Let's do the same with visits
visits.index.rename('visit_id', inplace=True)
print(visits)

# A convenient benefit to naming the pet_id index is that we can rebuild the inner join from before using on='pet_id'
# instead of setting left_index=True and right_on='pet_id'.
pets_visits_inner = pd.merge(left=pets, right=visits, how='inner', on='pet_id')
print(pets_visits_inner)

# When you use the on parameter like this, pandas searches both tables for a matching column name and/or row index to
# merge the tables with.
# Also notice that this result is slightly different from our previous version -
# specifically the resulting row index is different and the resulting column order is different.
# I'll touch on that a bit later.

# ***** LEFT JOIN *****
# The result of a left join retains all and only the keys in the left table.
# Let's see it in action, again making pets the left table and visits the right table, joining on pet_id.

pets_visits_left = pd.merge(left=pets, right=visits, how='left', on='pet_id')
print(pets_visits_left)
#    pet_id             name   type        date
# 0      71     Mr. Snuggles    cat  2019-04-05
# 1      42  Honey Chew Chew    dog  2019-03-15
# 2      42  Honey Chew Chew    dog  2019-04-06
# 3      42  Honey Chew Chew    dog  2019-04-12
# 4      11        Professor    dog         NaN
# 5      98    Chairman Meow    cat  2019-04-12
# 6      42     Neighbelline  horse  2019-03-15
# 7      42     Neighbelline  horse  2019-04-06
# 8      42     Neighbelline  horse  2019-04-12

# Notice:

# 1. The result includes pet_id 11 which exists in the left table (pets) but not the right table (visits).
# 2. pet_id 42 occurs six times in the result because its three instances in the left table each matched to
# two instances in the right table.

# ***** RIGHT JOIN *****
# Exact same thing as left join but reversed
pets_visits_right = pd.merge(left=pets, right=visits, how='right', on='pet_id')
print(pets_visits_right)
# pet_id             name   type        date
# 0      42  Honey Chew Chew    dog  2019-03-15
# 1      42     Neighbelline  horse  2019-03-15
# 2      31              NaN    NaN  2019-03-15
# 3      71     Mr. Snuggles    cat  2019-04-05
# 4      42  Honey Chew Chew    dog  2019-04-06
# 5      42     Neighbelline  horse  2019-04-06
# 6      98    Chairman Meow    cat  2019-04-12
# 7      42  Honey Chew Chew    dog  2019-04-12
# 8      42     Neighbelline  horse  2019-04-12

# In this case, pet_id 11 is excluded but pet_id 31 is retained in the result.

# ***** OUTER JOIN *****
# Includes all keys from both tables
pets_visits_outer = pd.merge(left=pets, right=visits, how='outer', on='pet_id')
print(pets_visits_outer)
#    pet_id             name   type        date
# 0      71     Mr. Snuggles    cat  2019-04-05
# 1      42  Honey Chew Chew    dog  2019-03-15
# 2      42  Honey Chew Chew    dog  2019-04-06
# 3      42  Honey Chew Chew    dog  2019-04-12
# 4      42     Neighbelline  horse  2019-03-15
# 5      42     Neighbelline  horse  2019-04-06
# 6      42     Neighbelline  horse  2019-04-12
# 7      11        Professor    dog         NaN
# 8      98    Chairman Meow    cat  2019-04-12
# 9      31              NaN    NaN  2019-03-15

# ***** ANTI JOIN *****
# Unfortunately merge() doesn't support anti-join which answers the question
# "Which records from table A don't match any records from table B?"
# However, cooking up an anti-join is not terribly difficult.
# Observe the following two techniques (and their differences).

# Anti-Join Method 1
# Suppose we want to see which records in the pets table don't have a matching record in the visits table
# via pet_id. We can start by doing an outer join with the indicator=True.
outer = pd.merge(left=pets, right=visits, how='outer', on='pet_id', indicator=True)
print(outer)
# The result includes a column named 'merge' that indicates if the corresponding record came from the
# _left table, the right table, or both tables.
# Filtering this result where _merge == 'left_only' identifies pets that don't exist in visits.
# This equates to an anti-join between pets and visits on pet_id.
a_not_in_b = outer.loc[outer._merge == 'left_only']
print(a_not_in_b)
#    pet_id       name type date     _merge
# 7      11  Professor  dog  NaN  left_only
# This technique is simple but memory inefficient, as the outer join creates a large intermediate table.

# Anti-Join Method 2 - using .isin method
# The second method is a little trickier, but it's more memory efficient.
# The basic idea is, for each pet_id in the pets table,
# we check if it exists in the visits table using the isin() method.
# Then we negate the result and use that to subset the pets table.

# So if we do pets.index.isin(visits.pet_id) we get back a boolean array indicating
# whether each pet_id in the pets table also exists in the visits table.
a_not_in_b_alt = pets.index.isin(visits.pet_id)
print(a_not_in_b_alt)
# array([ True,  True, False,  True,  True])

# Then we can negate that array and use it as a boolean index to subset the pets table.
a_not_in_b_alt = pets.loc[~pets.index.isin(visits.pet_id)]
print(a_not_in_b_alt)
#              name type
# pet_id
# 11      Professor  dog

# Since the visits table includes duplicate pet_ids,
# we can slightly improve this by using only its unique pet_ids.
a_not_in_b_alt = pets.loc[~pets.index.isin(visits.pet_id.unique())]
print(a_not_in_b_alt)
