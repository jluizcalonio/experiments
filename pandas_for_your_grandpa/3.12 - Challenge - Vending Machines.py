import pandas as pd
import numpy as np

# You own a collection of vending machines, and you want to evaluate your inventory.
# Given a DataFrame of (machine, product, stock),
# determine the number of machines carrying each product and how many of them are out of stock.

machine_products = pd.DataFrame({
    'machine': ['abc', 'abc', 'def', 'def', 'def', 'ghi'],
    'product': ['skittles', 'soap', 'soap', 'm&ms', 'skittles', 'm&ms'],
    'stock': [10, 0, 15, 2, 0, 3]
})

print(machine_products)

# Build a new DataFrame with product as the row index, and calculated columns n_machines and n_machines_empty.

# TEACHER'S SOLUTION

# 1. Create a function that takes a Series and counts the number of elements which are zero.
def count_zero(x): return (x == 0).sum()

# 2. Then, group the DataFrame by product and use .agg with some named tuples to count the number of rows in each group
# (the number of machines carrying each product) and to count the number of machines that are out of stock for each
# product.
machine_products.groupby('product').agg(
    n_machines=('stock', 'count'),
    n_machines_empty=('stock', count_zero)
)
