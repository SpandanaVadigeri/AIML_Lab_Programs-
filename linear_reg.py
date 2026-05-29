import numpy as np 
import matplotlib.pyplot as plt


Data = {
    'weight': [140, 155, 159, 179, 200, 212],
    'height': [69, 62, 67, 70, 71, 72]
}

x = np.array(Data['weight'])
y = np.array(Data['height'])

x_mean = np.mean(x)
y_mean = np.mean(y)

numerator = np.sum((x - x_mean) * (y - y_mean))
denominator = np.sum((x - x_mean)**2)

slope = numerator / denominator 
intercept = y_mean - slope * x_mean 

regression_line = slope * x + intercept #  We are calculating the predicted height values (regression_line) for each weight in the dataset using the slope and intercept calculated from the linear regression formula. The regression_line variable will contain the predicted height values corresponding to each weight in the x array, which can be used to visualize the linear relationship between weight and height in a scatter plot along with the regression line.

print(f"Slope: {slope}")
print(f"Intercept: {intercept}")
print(f"Actual values: {y}")
print(f"Predicted values :{regression_line}")

plt.scatter(x,y,label='Data Points')
plt.plot(x, regression_line, label="Regression Line")
plt.title("Linear Regression")
plt.xlabel("Weight")
plt.ylabel("Height")
plt.legend()
plt.show()

user_weight = float(input("Enter the weight:"))
predicted_height = slope * user_weight + intercept 
print(f"Predicted height of {user_weight} : {predicted_height:.2f}")
          
