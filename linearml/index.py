import numpy as np
from sklearn.linear_model import LinearRegression

# Training data
X = np.array([[500], [700], [900], [1100], [1300]])
y = np.array([50, 70, 90, 110, 130])

model = LinearRegression()
model.fit(X, y)

prediction = model.predict([[1000]])
print(f"Prediction for House with Area 1000 sq ft: {prediction[0]}")