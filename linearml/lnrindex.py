from sklearn.linear_model import LinearRegression
import numpy as np

# Training data
X = np.array([
    [1000],
    [2000],
    [3000],
    [4000],
    [5000]
])


y = np.array([
    20,
    35,
    50,
    70,
    85
])

model = LinearRegression()
model.fit(X, y)


# 3. Naye input ke liye prediction
prediction = model.predict([[6000]])
print("Predicted Sales:", prediction[00])
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)
print("Model Score:", model.score(X, y))