"""Lab 7, Task 1: Plot the histogram for each column."""

# Dataset: https://github.com/ourcodingclub/CC-python-pandas-matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("scottish_hills.csv")
numeric_columns = df.select_dtypes(include=[np.number])
numeric_columns.hist(bins=15)
plt.show()
