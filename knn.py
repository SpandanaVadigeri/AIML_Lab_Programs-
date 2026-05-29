import numpy as np 
from collections import Counter  # Counter is a class from the collections module in Python that is used to count the occurrences of elements in a collection, such as a list or an array. It provides a convenient way to count the frequency of each unique element and can be used to find the most common elements in a dataset, which is particularly useful in the k-nearest neighbors (KNN) algorithm for classification tasks.

X = np.array([ [1, 2], [2, 3], [3, 3], [6, 5], [7, 7], [8, 6] ]) # Sample data points, we are creating a numpy array X that contains 6 data points, each with 2 features (x and y coordinates). The first three points belong to class 'A' and the last three points belong to class 'B'. This dataset will be used for training the KNN algorithm to classify new data points based on their proximity to these existing points.

y = np.array(['A','A','A','B','B','B']) # Corresponding labels for the data points in X, we are creating a numpy array y that contains the class labels corresponding to each data point in X. The first three labels are 'A' for the first three data points, and the last three labels are 'B' for the last three data points. This array will be used as the target variable for training the KNN algorithm, allowing it to learn how to classify new data points based on their proximity to these labeled points.

def euclidean_distance(a,b): #  Euclidean distance is a measure of the straight-line distance between two points in a multi-dimensional space. In the context of the KNN algorithm, it is used to calculate the distance between a test point and each of the training data points to determine which ones are closest. The function takes two points 'a' and 'b' as input, calculates the difference between them, squares the differences, sums them up, and then takes the square root to return the Euclidean distance.
    return np.sqrt(np.sum((a-b)**2))

def knn(X,y,test_point,k):  # The knn function implements the K-Nearest Neighbors algorithm for classification. It takes the training data points X, their corresponding labels y, a test point that we want to classify, and the number of nearest neighbors k as input. The function calculates the distance from the test point to each of the training points, identifies the k nearest neighbors based on these distances, and then determines the most common class label among
    distances=[]

    for i in range(len(X)): # We are iterating over each data point in the training dataset X using a for loop. The variable 'i' represents the index of the current data point, which allows us to access both the data point itself (X[i]) and its corresponding label (y[i]) in the arrays. This loop is essential for calculating the distance from the test point to each training point and collecting the distances along with their associated labels for further processing in the KNN algorithm.
        dist = euclidean_distance(X[i],test_point) # We are calling the euclidean_distance function to calculate the distance between the current training data point X[i] and the test point. This distance is a measure of how close the test point is to each of the training points in the feature space. The calculated distance will be used to determine which training points are nearest to the test point, which is a crucial step in the KNN algorithm for classification.
        distances.append((dist,y[i])) # We are appending a tuple containing the calculated distance and the corresponding label of the training data point to the distances list. This allows us to keep track of both the distance from the test point to each training point and the class label associated with each training point. Later in the KNN algorithm, we will sort this list based on the distances to identify the k nearest neighbors and determine their majority class label for classifying the test point.

    distances.sort(key = lambda x:x[0]) # We are sorting the distances list in ascending order based on the distance values. The key parameter in the sort function is set to a lambda function that takes each element x (which is a tuple of distance and label) and returns the first element of the tuple (x[0]), which is the distance. This sorting step is crucial for the KNN algorithm as it allows us to identify the k nearest neighbors by selecting the first k elements from the sorted list, which correspond to the closest training points to the test point.
    # can be written as : distances.sort() because by default, the sort function will sort the list of tuples based on the first element of the tuple, which is the distance in this case. However, using the key parameter with a lambda function makes it explicit that we are sorting based on the distance values, which can improve code readability and clarity for those who may not be familiar with how sorting works with tuples in Python.
    k_nearest = distances[:k] # We are slicing the sorted distances list to get the first k elements, which represent the k nearest neighbors to the test point. Each element in k_nearest is a tuple containing the distance from the test point to a training point and the corresponding label of that training point. This step is essential in the KNN algorithm as it allows us to focus on the closest training points when determining the class label for the test point based on the majority class among these neighbors.

    labels = [] # We are initializing an empty list called labels to store the class labels of the k nearest neighbors. After identifying the k nearest neighbors in the previous step, we will iterate through these neighbors and extract their corresponding class labels to populate this list. The labels collected in this list will then be used to determine the most common class label among the neighbors, which will be the predicted class for the test point in the KNN algorithm.
    for item in k_nearest: # We are iterating over each item in the k_nearest list, where each item is a tuple containing the distance and the corresponding label of a nearest neighbor. In this loop, we will extract the label from each tuple and append it to the labels list. This process allows us to gather all the class labels of the k nearest neighbors, which will be used to determine the majority class for classifying the test point in the KNN algorithm.
        labels.append(item[1]) # We are appending the second element of each tuple in k_nearest (item[1]) to the labels list. The second element of the tuple represents the class label of the nearest neighbor, while the first element (item[0]) represents the distance. By appending item[1] to the labels list, we are collecting the class labels of all k nearest neighbors, which will be used to determine the most common class label among

    return Counter(labels).most_common(1)[0][0]
    

test_point = np.array([5,5]) # We are creating a numpy array test_point that represents a new data point with coordinates (5, 5). This point will be classified using the KNN algorithm based on its proximity to the existing data points in X and their corresponding labels in y. The KNN algorithm will calculate the distance from this test point to each of the training points, identify the k nearest neighbors, and then determine the most common class label among those neighbors to classify the test point.

k=3

result = knn(X,y,test_point,k) # We are calling the knn function with the training data points X, their corresponding labels y, the test point we want to classify, and the number of nearest neighbors k. The function will return the predicted class label for the test point based on the majority class among its k nearest neighbors in the training dataset. The result will indicate whether the test point is classified as 'A' or 'B' based on its proximity to the existing data points in X.

print("Test Point:",test_point)
print("Predicted Class:",result)



import matplotlib.pyplot as plt

# Plot Class A points
A_points = X[y == 'A'] # We are creating a new array A_points that contains only the data points from X that belong to class 'A'. This is done by using boolean indexing, where we check which elements in the label array y are equal to 'A' and use that condition to filter the corresponding data points in X. The resulting A_points array will contain only the data points that are labeled as 'A', which we will plot separately from the points labeled as 'B' for visualization purposes in the KNN classification task.
plt.scatter(
    A_points[:,0],
    A_points[:,1],
    label='Class A',
    s=100
)

# Plot Class B points
B_points = X[y == 'B']
plt.scatter(
    B_points[:,0],
    B_points[:,1], 
    label='Class B',
    s=100
)

# Plot Test Point
plt.scatter(
    test_point[0],
    test_point[1],
    marker='X',
    s=250,
    label='Test Point'
)

plt.xlabel("X")
plt.ylabel("Y")
plt.title("KNN Classification")
plt.legend()
plt.grid(True)

plt.show()