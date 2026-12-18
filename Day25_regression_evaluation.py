# Day 25: Regression Model Evaluation

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Actual values
y_actual = [20, 30, 40, 50, 60]

# Predicted values
y_predicted = [22, 28, 42, 48, 58]

# Calculate MAE
mae = mean_absolute_error(y_actual, y_predicted)

# Calculate MSE
mse = mean_squared_error(y_actual, y_predicted)

# Calculate RMSE
rmse = mse ** 0.5

# Calculate R2 Score
r2 = r2_score(y_actual, y_predicted)

# Display results
print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)
