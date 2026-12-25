"""Lab 7, Task 2: Draw sub-plots in four rows and a single column."""

# Dataset: https://github.com/ourcodingclub/CC-python-pandas-matplotlib
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("scottish_hills.csv")

fig, axes = plt.subplots(4, 1, figsize=(8, 14))

axes[0].hist(df["Height"].dropna(), bins=15)
axes[0].set_title("Height Distribution")

axes[1].hist(df["Latitude"].dropna(), bins=15)
axes[1].set_title("Latitude Distribution")

axes[2].hist(df["Longitude"].dropna(), bins=15)
axes[2].set_title("Longitude Distribution")

axes[3].scatter(df["Latitude"], df["Longitude"])
axes[3].set_title("Longitude vs Latitude")

plt.tight_layout()
plt.show()
