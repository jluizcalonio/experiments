import pandas as pd
import numpy as np

# dtype='string' allows for NaN values and forces the elements to be of string type.
cajun = pd.Series(['gumbo', 'crawfish boil', 'Mardi Gras', 'pirogue', pd.NA, 'Zatarains'], dtype='string')
print(cajun)

# The .str accessor of a Series of strings gives us a string methods object from which we can call each
# of the string processing methods (check 'StringMethods' below).
print(cajun.str)
# <pandas.core.strings.accessor.StringMethods object at 0x00000172FE854D50>

cajun.str.upper()  # Returns a Series of upper case strings
cajun.str.lower()  # Returns a Series of lower case strings
cajun.str.len()  # Returns the number of characters in each string
cajun.str.split(' ')  # Splits each string along some specified delimiter and put the resulting substrings in a list
cajun.str.split(' ').str.get(0)  # Chaining the above with this command allows to pick out the Nth substring in each
                                 # list
cajun.str.replace(pat=' ', repl='-', regex=False)  # Replaces part of a string with another string. In this example,
                                                   # we're replacing spaces with dashes.
cajun.str.cat(sep='_')  # Concatenates the strings together using some specified separator
cajun.str.cat(['1', '2', '3', '4', '5', '6'], sep=' ')  # Or we can just use cat to concatenate a series of strings
                                                        # with anoher same-sized series or list of strings
cajun.str[0]  # You can use string indexing to pick out a certain character or group of characters by position.
              # In this example, we pick the first character in each string
print(cajun.str[0])
# 0       g
# 1       c
# 2       M
# 3       p
# 4    <NA>
# 5       Z
# dtype: string

cajun.str[:3]  # Here we pick out charaacters up to but excluding the 4th character
cajun.str[-1]  # Here we pick put the last character of each string

cajun.str.startswith('p')  # Checks if the string starts with the letter between parentheses. In this case, letter p.
print(cajun.str.startswith('p'))
# 0    False
# 1    False
# 2    False
# 3     True
# 4     <NA>
# 5    False
# dtype: boolean

cajun.str.endswith('s')  # Almost the same as above, but checks if it ends with the letter 's'.
print(cajun.str.endswith('s'))

cajun.str.contains('bo', regex=False)  # Checks if the string contains another string or regular expression.
print(cajun.str.contains('bo', regex=False))
# 0     True
# 1     True
# 2    False
# 3    False
# 4     <NA>
# 5    False
# dtype: boolean

cajun.str.extract(r'(\b[A-Z][a-z]+\b)')  # Extracts the first matching substring using a regular expression with
                                         # as least one capture group. In this example, here we extract the first word
                                         # that starts with a capital letter
print(cajun.str.extract(r'(\b[A-Z][a-z]+\b)'))
#            0
# 0       <NA>
# 1       <NA>
# 2      Mardi
# 3       <NA>
# 4       <NA>
# 5  Zatarains

cajun.str.extractall(r'(\b[A-Z][a-z]+\b)')  # Same as above but returns every matching substring, but the output is
                                            # in a different format
print(cajun.str.extractall(r'(\b[A-Z][a-z]+\b)'))
#                  0
#   match
# 2 0          Mardi
#   1           Gras
# 5 0      Zatarains

# You can also add prefixes or suffixes directly to the Series:
cajun = 'i like ' + cajun + ' a lot'
print(cajun)
# 0            i like gumbo a lot
# 1    i like crawfish boil a lot
# 2       i like Mardi Gras a lot
# 3          i like pirogue a lot
# 4                          <NA>
# 5        i like Zatarains a lot
# dtype: string
