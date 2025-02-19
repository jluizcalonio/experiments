import pandas as pd
import numpy as np

# This will return the index as it is named, and not the position
x = pd.Series([5, 10, 15, 20, 25, 30])
print(x[1])  # output: 10 Why? Because the index for 10 is 1 and also happens to be position 1 if it were a list

x.index = [3, 4, 1, 0, 2, 5]  # Here I am changing the index labels of the series.
print(x[1])  # output: 15 Why? Because after the change, the index for 15 is 1, so it's not related to list position

# If you want to select by position, use Series.iloc
# .iloc
print(x.iloc[1])  # Output: 10 Why? Because 10 is at position 1, regardless of index
print(x.iloc[2])  # Output: 15 Why? Because 15 is at position 2, regardless of index
print(x.iloc[-1])  # Output: 30 position -1 is the last
print(x.iloc[1:4:2])  # Output: 10, 20 Pega a posição 1 (inclusivo) até a posição 4 (exclusivo, ou seja, exclue o
                      # elemento na posição 4), com um incremento de 2 (ou seja, avança a dois passos e não um)
print(x.iloc[[0, 2, 3]])  # Output: 5, 15, 20

# Changing indexes
# By default, indexes will start at 0 and increment.
grades = pd.Series([82, 94, 77, 89, 91, 54])
print(grades)

# But we can change the indexes to strings.
grades.index = ["homer", "magoulos", "illana", "sana", "ululaco", "jana"]
print(grades)
# This is useful because it's more descriptive. It's easier this way if I want to check the grades for a
# student, so I can basically use grades[studentname] to check it. See the example below:
print(grades["homer"])  # Output: 82

# .iloc vs .loc
# Note something interesting: if you ask for grades[0], pandas will figure out you're looking for an
# element in position 0 rather than label 0, because you used an integer for a string index.
print(grades[0])  # Output: 82

# But be aware that in the future it will be deprecated, and they will be treated according to labels
# so, avoid it and use .iloc for positional indexing or .loc for label indexing.
print(grades.loc["sana"])  # Output: 89

# We can also use slicing with .loc
print(grades.loc["homer":"sana"])  # This will show you the elements starting with "homer" until "sana"

# Multiple indexing with .loc
print(grades.loc[["homer", "sana", "jana"]])  # This will show you the elements indexed by "homer", "sana" and "jana"

# Range index vs int64 index
# O RangeIndex é um tipo de índice que é usado por padrão quando você cria um DataFrame sem especificar um índice.
# Ele é semelhante ao conceito de um intervalo (range) de valores inteiros, começando de 0 e indo até o número total de
# linhas no DataFrame menos 1.
# O RangeIndex é eficiente em termos de armazenamento e performance e é especialmente útil ao lidar com grandes
# conjuntos de dados onde o índice é apenas uma sequência de números inteiros.
million_range = pd.Series(np.random.normal(size=10**7))
print(million_range)
print(million_range.index)  # output: RangeIndex(start=0, stop=10000000, step=1)
# Basicamente ele armazena três valores: start, stop e step.

# O Int64Index é um tipo de índice onde os valores do índice são explicitamente do tipo int64.
# A vantagem do index int64 é que ele pode armazenar índices duplicados, pois você pode determinar os índices.
million_int64 = pd.Series(np.random.normal(size=10**7), index=np.arange(10**7))
print(million_int64)
print(million_int64.index)

# Overwriting data in a Series
example = pd.Series([10, 20, 30, 40, 50], index=["a", "b", "c", "d", "e"])
print(example)

# The pairs below achieve the same results
example.iloc[1] = 200
example.loc["b"] = 200
print(example)

example.iloc[[0, 1, 2]] = 99
example.loc[["a", "b", "c"]] = 99
print(example)

example.iloc[:3] = 100  # Note that with .iloc the last position is excluded
print(example)
example.loc["a":"c"] = 100  # Note that with .loc, the last label is not excluded
print(example)

# Overwriting the values without changing the indexes
new_vals = np.array([1, 2, 3, 4, 5])

# If you use example = pd.Series(new_vals) you will overwrite the values but also the indexes
# Use this if you want to preserve the indexes
example.iloc[:] = new_vals
print(example)

