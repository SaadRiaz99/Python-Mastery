import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split


X = np.array([[1], [2], [3], [4], [5],
              [6], [7], [8], [9], [10]])

y = np.array([120, 210, 290, 390, 480,
              610, 690, 810, 890, 980])


X_train, X_test, y_train , y_test = train_test_split(
    X,y,
    test_size=0.2,
    random_state=42
)
model = LinearRegression()
model.fit(X_train, y_train)

# Test predictions
predictions = model.predict(X_test)

print("Training Data:", X_train.flatten())
print("Testing Data:", X_test.flatten())

print("Actual Prices:", y_test)
print("Predicted Prices:", predictions)

print("MSE:", mean_squared_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))