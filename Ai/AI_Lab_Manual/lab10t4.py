"""Lab 10, Pandas Program 4: Create a Series with custom indices."""

import pandas as pd

fruits = ['apples', 'oranges', 'cherries', 'pears']
quantities = [20, 33, 52, 10]
S = pd.Series(quantities, index=fruits)
print(S)
