import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
# Training data
X = np.array([[3], [1], [5], [4], [10]])
y = np.array([300, 100, 500, 400, 1000])

model = LinearRegression()
model.fit(X, y)
prediction = model.predict(X)
print("Total price" ,y)
print("Predicted price" ,prediction)

print("Coefficient:", model.coef_[0])
print("Intercept:", model.intercept_)
print("Prediction for 6 kg:", model.predict([[6]])[0])
print("Mean Squared Error:", mean_squared_error(y, prediction))
print("R-squared:", r2_score(y, prediction))
# print(model.predict([[1500]]))