"""Lab 7, Task 5: Find the probability of a hill having a height above 1200 feet."""

# Dataset: https://github.com/ourcodingclub/CC-python-pandas-matplotlib
import pandas as pd

df = pd.read_csv("scottish_hills.csv")

total = len(df)
count = (df["Height"] > 1200).sum()
probability = count / total

print("Total Hills:", total)
print("Hills above 1200 feet:", count)
print("Probability:", probability)
print("Percentage:", probability * 100)
