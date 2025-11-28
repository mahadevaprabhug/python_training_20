"""
Plotting Graphs using

1) seaborn
    https://pypi.org/project/seaborn/
2) matplotlib
    https://pypi.org/project/matplotlib/
"""
print("Get Expenses Data")
print("-"*20)
# ----------------

import pandas as pd
expenses_data_df = pd.read_excel("my_expenses.xlsx")
print(expenses_data_df)

print("#"*40, end="\n\n")
################################

print("Get Expenses Data")
print("-"*20)
# ----------------

import pandas as pd
expenses_data_df = pd.read_excel("my_expenses.xlsx")
print(expenses_data_df)

print("#"*40, end="\n\n")
################################

print("Graph-1: Line Graph")
print("-"*20)
# ----------------

import matplotlib.pyplot as plt
plt.title("Graph-1: Line Graph : Using seaborn")

import seaborn as sns
sns.lineplot(expenses_data_df)

plt.show()

print("#"*40, end="\n\n")
################################

print("Graph-2: Line Graph")
print("-"*20)
# ----------------

import matplotlib.pyplot as plt
plt.title("Graph-2: Line Graph : Using seaborn")

import seaborn as sns
sns.lineplot(data=expenses_data_df, x="Month", y="Amount Spent")

plt.show()

print("#"*40, end="\n\n")
################################

print("Graph-3: Bar Graph")
print("-"*20)
# ----------------

import matplotlib.pyplot as plt
plt.title("Graph-3: Bar Graph : Using seaborn")

import seaborn as sns
sns.barplot(data=expenses_data_df, x="Month", y="Amount Spent")

plt.show()

print("#"*40, end="\n\n")
################################

print("Graph-4: Bar Graph : Using matplotlib")
print("-"*20)
# ----------------

import matplotlib.pyplot as plt

plt.title("Graph-4: Bar Graph : Using matplotlib")

x = expenses_data_df["Month"]
y = expenses_data_df["Amount Spent"]
plt.bar(x, y)

plt.show()

print("#"*40, end="\n\n")
################################
