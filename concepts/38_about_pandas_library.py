"""
About Pandas library
- Pandas library is written for tabular data processing
- Pandas library is having many functions, many classes
- In Pandas library, main class name is 'DataFrame'
- 'DataFrame' class is having methods related tabular data processing
    starting from sum, mean, to more advanced methods
"""
print("Inside pandas library")
print("-"*20)
# ----------------

import pandas as pd
print(dir(pd))

print("#"*40, end="\n\n")
################################

print("Inside DataFrame class")
print("-"*20)
# ----------------

import pandas as pd
print(dir(pd.DataFrame))

print("#"*40, end="\n\n")
################################


print("DataFrame example-1")
print("Store Values")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([ [10, 20, 30, 40, 50], [60, 70, 80, 90, 100], [110, 120, 130, 140, 150] ])
print(my_df)

print("#"*40, end="\n\n")
################################

print("DataFrame example-2")
print("Store Values")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([ [10, 20, 30, 40, 50], [60, 70, 80, 90, 100], [110, 120, 130, 140, 150] ],
                     index=["r1", "r2", "r3"],
                     columns=["c1", "c2", "c3", "c4", "c5"]
                     )
print(my_df)

print("#"*40, end="\n\n")
################################

print("DataFrame example-3")
print("Trying one method i.e, sum()")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([ [10, 20, 30, 40, 50], [60, 70, 80, 90, 100], [110, 120, 130, 140, 150] ])

print("my_df:", my_df, sep="\n", end="\n\n")

print("columnwise sum:", my_df.sum(), sep="\n", end="\n\n")

print("sum(entire data):", my_df.sum().sum(), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
################################


print("DataFrame example-4")
print("Slicing:")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([ [10, 20, 30, 40, 50], [60, 80, 90, 100], [110, 120, 130] ])

print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[row_index , col_index]

print("One Cell:", my_df.iloc[0,0], sep="\n", end="\n\n")

print("my_df:", my_df, sep="\n", end="\n\n")
print("One Row:", my_df.iloc[0,:], sep="\n", end="\n\n") # 0th row, all columns

print("my_df:", my_df, sep="\n", end="\n\n")
print("One Column:", my_df.iloc[ : , 0], sep="\n", end="\n\n") # all rows, 0th column

print("my_df:", my_df, sep="\n", end="\n\n")
print("Few Rows, Few Columns:", my_df.iloc[ 1:3 , 2:5], sep="\n", end="\n\n") # all rows, 0th column
# rows included: 1, 2
# columns included: 2, 3, 4

print("#"*40, end="\n\n")
################################
