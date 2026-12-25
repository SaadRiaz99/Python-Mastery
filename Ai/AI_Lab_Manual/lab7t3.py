"""Lab 7, Task 3: Draw a plot with the first and last column only."""

# Dataset: https://github.com/ourcodingclub/CC-python-pandas-matplotlib
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("scottish_hills.csv")
selected_data = df.iloc[:, [0, -1]]

fig, ax = plt.subplots(figsize=(10, 5))
ax.axis("off")
ax.table(cellText=selected_data.values, colLabels=selected_data.columns, loc="center")
plt.title("Hill Name and OS Grid Ref")
plt.show()
