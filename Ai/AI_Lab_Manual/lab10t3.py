"""Lab 10, Pandas Program 3: Compare a Series' values with a NumPy array."""

import numpy as np
import pandas as pd

S = pd.Series([11, 28, 72, 3, 5, 8])
X = np.array([11, 28, 72, 3, 5, 8])

print(X)
print(S.values)
print(type(S.values), type(X))
