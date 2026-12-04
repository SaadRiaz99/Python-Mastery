import numpy as np
from sklearn.linear_model import LinearRegression

# Training data
X = np.array([[3], [1], [5], [4], [10]])
y = np.array([300, 100, 500, 400, 1000])

model = LinearRegression()
model.fit(X, y)

prediction = model.predict([[11]])
print(f"Prediction for House with Area 1000 sq ft: {prediction[0]}")
print(model.coef_)
print(model.intercept_)
# print(model.predict([[1500]]))