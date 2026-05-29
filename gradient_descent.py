import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# DATA
# ----------------------------
weights = [120, 130, 140, 150, 160, 170, 180, 190, 200]
heights = [61, 63, 64, 66, 68, 69, 72, 73, 75]

x = np.array(weights, dtype=float)
y = np.array(heights, dtype=float)

# ----------------------------
# NORMALIZATION (IMPORTANT FIX)
# ----------------------------
x_mean = np.mean(x)
x_std = np.std(x)

x_norm = (x - x_mean) / x_std # We are normalizing the input data x using z-score normalization. This is done by subtracting the mean (x_mean) from each element in x and then dividing by the standard deviation (x_std). The resulting x_norm variable will contain the normalized values of x, which have a mean of 0 and a standard deviation of 1. Normalization is important in gradient descent to ensure that the features are on a similar scale, which can help improve the convergence of the algorithm and lead to better performance.

# ----------------------------
# BASIC VARIABLES
# ----------------------------
n = len(x_norm)

m = 0.0
c = 0.0

# ----------------------------
# HYPERPARAMETERS (FIXED)
# ----------------------------
learning_rate = 0.01
epochs = 1000

# ----------------------------
# TRAINING
# ----------------------------
for epoch in range(epochs):

    y_pred = m * x_norm + c

    error = y - y_pred

    dm = (-2 / n) * np.sum(x_norm * error)
    dc = (-2 / n) * np.sum(error)

    m = m - learning_rate * dm
    c = c - learning_rate * dc

# ----------------------------
# FINAL PREDICTION
# ----------------------------
y_pred = m * x_norm + c

# ----------------------------
# R² SCORE
# ----------------------------
y_mean = np.mean(y)

ss_total = np.sum((y - y_mean) ** 2)
ss_residual = np.sum((y - y_pred) ** 2)

r2 = 1 - (ss_residual / ss_total)

# ----------------------------
# OUTPUT
# ----------------------------
print("\nFINAL RESULTS")
print("-----------------------")
print("Slope (m):", m)
print("Intercept (c):", c)
print("R² Score:", r2)

# ----------------------------
# PLOT (SORTED FOR CLEAN LINE)
# ----------------------------
sorted_indices = np.argsort(x) # We are creating an array of sorted indices based on the original x values using np.argsort(x). This will allow us to sort the x values and their corresponding predicted y values (y_pred) in ascending order of x for a cleaner visualization of the regression line. By using these sorted indices, we can ensure that the points on the plot are connected in the correct order, resulting in a more accurate representation of the linear relationship between weight and height in our linear regression model.
# argsort returns the indices that would sort the array x, which we can then use to sort both x and y_pred for plotting the regression line in the correct order.

plt.scatter(x, y, label='Actual Data')
plt.plot(x[sorted_indices], y_pred[sorted_indices], label='Regression Line')
# We are creating a scatter plot of the original x and y data points using plt.scatter(x, y) and labeling it as 'Actual Data'. We are also plotting the regression line using plt.plot(x[sorted_indices], y_pred[sorted_indices]) by sorting the x values and their corresponding predicted y values (y_pred) based on the sorted indices. This ensures that the regression line is plotted in the correct order, providing a clear visualization of the linear relationship between weight and height in our linear regression model. The label for the regression line is set to 'Regression Line' for clarity in the legend.

plt.xlabel("Weight")
plt.ylabel("Height")
plt.title("Linear Regression using Gradient Descent")

plt.legend()
plt.show()

# ----------------------------
# USER INPUT
# ----------------------------
user_weight = float(input("\nEnter weight: "))

# Normalize input SAME WAY
user_weight_norm = (user_weight - x_mean) / x_std

predicted_height = m * user_weight_norm + c

print("Predicted Height:", round(predicted_height, 2))