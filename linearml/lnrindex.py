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

print("Weight:", round(model.coef_[0], 2))
print("Intercept:", round(model.intercept_, 2))
print("6 hours ke predicted marks:", round(prediction[0], 2))