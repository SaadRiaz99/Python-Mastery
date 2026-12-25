"""Lab 7, Task 4: Transform data into an array and apply a bell curve."""

# Dataset: https://github.com/ourcodingclub/CC-python-pandas-matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("scottish_hills.csv")

data = df["Height"].dropna().to_numpy()
mean = np.mean(data)
std = np.std(data)

x = np.linspace(min(data), max(data), 100)
bell_curve = (1 / (std * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mean) / std) ** 2)

plt.hist(data, bins=15, density=True, alpha=0.6)
plt.plot(x, bell_curve)
plt.title("Bell Curve of Hill Heights")
plt.xlabel("Height")
plt.ylabel("Density")
plt.show()

print("Mean:", mean)
print("Standard Deviation:", std)
