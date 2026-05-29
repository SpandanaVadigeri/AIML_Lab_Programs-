
import numpy as np
import pandas as pd

# ---------------------------------------------------------
# STEP 1 : READ CSV FILE
# ---------------------------------------------------------
data = pd.read_csv("house_price.csv")

# ---------------------------------------------------------
# STEP 2 : INPUT FEATURES AND OUTPUT
# ---------------------------------------------------------
x = data[["Area", "Bedrooms", "Age"]].values # We are extracting the input features (Area, Bedrooms, Age) from the DataFrame data and converting them into a NumPy array using .values. This will allow us to perform numerical operations on the input features during the training of our multilinear regression model. The resulting x variable will contain the values of the input features for each sample in the dataset, which we will use to predict the target variable (Price).
y = data["Price"].values

# ---------------------------------------------------------
# STEP 3 : NORMALIZATION (IMPORTANT FIX)
# ---------------------------------------------------------
x_mean = np.mean(x, axis=0) # We are calculating the mean of each column (feature) in the input array x using np.mean(x, axis=0). This will give us an array of mean values for each feature (Area, Bedrooms, Age) across all samples in the dataset. The x_mean variable will be used to normalize the input features by centering them around zero, which can help improve the performance of our multilinear regression model during training.
# example : if x is a 2D array with shape (n_samples, n_features), then x_mean will be a 1D array with shape (n_features,) containing the mean of each feature across all samples.

x_std = np.std(x, axis=0)

x = (x - x_mean) / x_std

# ---------------------------------------------------------
# STEP 4 : BASIC INFO
# ---------------------------------------------------------
n = len(x)

# ---------------------------------------------------------
# STEP 5 : INITIAL VALUES
# ---------------------------------------------------------
m1 = 0.0
m2 = 0.0
m3 = 0.0
c = 0.0

# ---------------------------------------------------------
# STEP 6 : TRAINING SETTINGS (FIXED)
# ---------------------------------------------------------
learning_rate = 0.01
epochs = 1000

# ---------------------------------------------------------
# STEP 7 : TRAINING (GRADIENT DESCENT)
# ---------------------------------------------------------
for epoch in range(epochs):

    y_pred = (
        m1 * x[:, 0] + # We are calculating the predicted price values (y_pred) for each sample in the dataset using the current values of the coefficients (m1, m2, m3) and the intercept (c) in our multilinear regression model. The predicted price is calculated as a linear combination of the input features (Area, Bedrooms, Age) multiplied by their corresponding coefficients, plus the intercept. The resulting y_pred variable will contain the predicted price values for each sample based on the current state of the model parameters, which we will use to calculate the error and update the parameters during training.
        m2 * x[:, 1] + # : x[:, 0] represents the first feature (Area), x[:, 1] represents the second feature (Bedrooms), and x[:, 2] represents the third feature (Age). The coefficients m1, m2, and m3 correspond to the weights assigned to each of these features in the linear regression model, while c is the intercept term that allows the regression line to fit the data even when all features are zero.
        m3 * x[:, 2] +
        c
    )

    error = y - y_pred

    dm1 = (-2 / n) * np.sum(x[:, 0] * error)
    dm2 = (-2 / n) * np.sum(x[:, 1] * error)
    dm3 = (-2 / n) * np.sum(x[:, 2] * error)
    dc = (-2 / n) * np.sum(error)

    m1 = m1 - learning_rate * dm1
    m2 = m2 - learning_rate * dm2
    m3 = m3 - learning_rate * dm3
    c = c - learning_rate * dc

# ---------------------------------------------------------
# STEP 8 : FINAL RESULTS
# ---------------------------------------------------------
print("\nFINAL VALUES")
print("----------------------")
print("m1 =", m1)
print("m2 =", m2)
print("m3 =", m3)
print("c =", c)

# ---------------------------------------------------------
# STEP 9 : FINAL PREDICTIONS
# ---------------------------------------------------------
y_pred = (
    m1 * x[:, 0] +
    m2 * x[:, 1] +
    m3 * x[:, 2] +
    c
)

print("\nACTUAL PRICES")
print(y)

print("\nPREDICTED PRICES")
print(y_pred)

# ---------------------------------------------------------
# STEP 10 : R² SCORE
# ---------------------------------------------------------
y_mean = np.mean(y)

ss_total = np.sum((y - y_mean) ** 2)
ss_residual = np.sum((y - y_pred) ** 2)

r2 = 1 - (ss_residual / ss_total)

print("\nR² Score:", r2)

# ---------------------------------------------------------
# STEP 11 : USER INPUT
# ---------------------------------------------------------
print("\nENTER HOUSE DETAILS")

area = float(input("Enter Area: "))
bedrooms = float(input("Enter Bedrooms: "))
age = float(input("Enter Age: "))

# Normalize input SAME WAY
input_data = np.array([area, bedrooms, age])
input_data = (input_data - x_mean) / x_std

# Prediction
predicted_price = (
    m1 * input_data[0] +
    m2 * input_data[1] +
    m3 * input_data[2] +
    c
)

print("\nPredicted House Price:", round(predicted_price, 2))