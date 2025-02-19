import pandas as pd
import numpy as np

# You polled five heterosexual couples on their hobbies.

couples = pd.DataFrame({
    'man': [
        ['fishing', 'biking', 'reading'],
        ['hunting', 'mudding', 'fishing'],
        ['reading', 'movies', 'running'],
        ['running', 'reading', 'biking', 'mudding'],
        ['movies', 'reading', 'yodeling']
    ],
    'woman': [
        ['biking', 'reading', 'movies'],
        ['fishing', 'drinking'],
        ['knitting', 'reading'],
        ['running', 'biking', 'fishing', 'movies'],
        ['movies']
    ]
})

print(couples)
#                                    man                               woman
# 0           [fishing, biking, reading]           [biking, reading, movies]
# 1          [hunting, mudding, fishing]                 [fishing, drinking]
# 2           [reading, movies, running]                 [knitting, reading]
# 3  [running, reading, biking, mudding]  [running, biking, fishing, movies]
# 4          [movies, reading, yodeling]                            [movies]

# For each couple, determine what hobbies each man has that his wife doesn’t and
# what hobbies each woman has that her husband doesn’t.

# TEACHER'S SOLUTION
# The key here is to use the Python's set data structure and its ability to efficiently calculate the difference
# between two sets.

# For example, if you have two sets
x = {'a', 'b', 'c', 'f'}
y = {'c', 'a', 'g'}

x - y  # Returns a set with the elements in x, not in y.
# {'b', 'f'}

y - x  # Returns a set with the elements in y, not in x.
# {'g'}

# In order to make use of sets for this challenge, first thing we need to do is convert the elements of couples from
# lists to sets.
# .map works well here since it applies some function to each element of the DataFrame

sets = couples.map(set)
# In this case, the function is simply set, since set(x) converts a list x into a set.

# Now let's compute the hobbies that each woman has, that her man doesn't.
# We can do that as follows:
woman_not_man = sets.diff(axis=1, periods=1).drop(columns='man')
print(woman_not_man)
#                woman
# 0           {movies}
# 1         {drinking}
# 2         {knitting}
# 3  {fishing, movies}
# 4                 {}

# Each DataFrame has a flexible .diff method that calculates the difference between elements.
# By specifying axis=1, we're telling pandas to calculate the difference between elements in each row.
# And by specifying periods=1, we're telling pandas for each element in some row, subtract the element one position
# behind it.

# In this case, the result is a DataFrame where the man column is full of NaNs and the woman column contains the set
# difference for woman hobbies minus man hobbies, which tells us what hobbies each woman has that her man doesn't.

# The last thing we need to do is just drop the man column with .drop(columns='man')

# Then we can repeat the same thing for each man, the only difference is that we have to set periods=-1, to subtract
# each element one position from the right, instead of from the left.
man_not_woman = sets.diff(axis=1, periods=-1).drop(columns='woman')

# And then to get our desired output format, we combine the DataFrames with pd.concat and reuse .map to convert the
# sets to a list.
hobbies_not_shared = pd.concat((man_not_woman, woman_not_man), axis=1).map(list)

print(hobbies_not_shared)
#                    man              woman
# 0            [fishing]           [movies]
# 1   [hunting, mudding]         [drinking]
# 2    [movies, running]         [knitting]
# 3   [reading, mudding]  [movies, fishing]
# 4  [reading, yodeling]                 []
