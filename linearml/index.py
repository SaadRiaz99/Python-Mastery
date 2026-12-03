import numpy as np
from sklearn.linear_model import LinearRegression

# Training data
X = np.array([[1000], [1500], [2000], [2500], [3000]])
y = np.array([100, 150, 200, 250, 300])

model = LinearRegression()
model.fit(X, y)

prediction = model.predict([[10000]])
print(f"Prediction for House with Area 10000 sq ft: {prediction[0]}")