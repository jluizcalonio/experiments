import pandas as pd
import numpy as np

# Given a DataFrame of married couples and a separate DataFrame with each person’s age,
# identify “cradle robbers”, people:
# who are at least 20 years older than their spouse and
# whose spouse is under the age of 30

couples = pd.DataFrame({
    'person1': ['Cody', 'Dustin', 'Peter', 'Adam', 'Ryan', 'Brian', 'Jordan', 'Gregory'],
    'person2': ['Sarah', 'Amber', 'Brianna', 'Caitlin', 'Rachel', 'Kristen', 'Alyssa', 'Morgan']
}).convert_dtypes()

ages = pd.DataFrame({
    'person': ['Adam', 'Alyssa', 'Amber', 'Brian', 'Brianna', 'Caitlin', 'Cody', 'Dustin', 'Gregory', 'Jordan',
               'Kristen', 'Rachel', 'Morgan', 'Peter', 'Ryan', 'Sarah'],
    'age': [62, 40, 41, 50, 65, 29, 27, 39, 42, 39, 33, 61, 43, 55, 28, 36]
}).convert_dtypes()

print(couples)
#    person1  person2
# 0     Cody    Sarah
# 1   Dustin    Amber
# 2    Peter  Brianna
# 3     Adam  Caitlin
# 4     Ryan   Rachel
# 5    Brian  Kristen
# 6   Jordan   Alyssa
# 7  Gregory   Morgan

# TEACHER'S SOLUTION
# 1. Convert the 'ages' DataFrame to a Series of ages indexed by the name of each person.
ages = ages.set_index('person').age
print(ages)

# 2. Then, call ages.loc[couples.person1] to get the age of each person 1.
print(ages.loc[couples.person1])

# 3. Since I want to insert it as a column into the couples DataFrame, I have to write this:
couples['age1'] = ages.loc[couples.person1].to_numpy()
# Note: # If we don't converto to numpy, pandas would try to use data alignment, inserting values from the
# right hand side into the left hand side, using matching index labels.

# 4. Do the same to get the age for each person 2.
couples['age2'] = ages.loc[couples.person2].to_numpy()

# 5. Then, I do some basic boolean filtering to indetify cases where person 1 is a cradle robber.
cr1 = couples.loc[(couples.age1 - couples.age2 >= 20) & (couples.age2 < 30), 'person1']
print(cr1)
cr2 = couples.loc[(couples.age2 - couples.age1 >= 20) & (couples.age1 < 30), 'person2']
print(cr2)

# 6. Lastly, use .concat to concatenate those Series together. And here he have the cd.
concat_series = pd.concat((cr1, cr2))
print(concat_series)
# 3      Adam
# 4    Rachel
# dtype: string
