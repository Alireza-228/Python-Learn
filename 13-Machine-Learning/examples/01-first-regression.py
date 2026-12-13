"""Tiny synthetic regression demonstration. Install scikit-learn first."""
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

# Synthetic toy data only; not a mining prediction model.
X = [[1], [2], [3], [4], [5], [6], [7], [8]]
y = [2.1, 3.9, 6.2, 7.8, 10.1, 11.9, 14.2, 15.8]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
model = LinearRegression().fit(X_train, y_train)
predictions = model.predict(X_test)
print("MAE:", mean_absolute_error(y_test, predictions))
