import numpy as np

X = np.array([ # Sample data points
    [1, 2],
    [1.5, 1.8],
    [5, 8],
    [8, 8],
    [1, 0.6],
    [9, 11]
])

k = 2 # Number of clusters

centroids = X[:k] # Initialize centroids as the first k points, means we are taking the first 2 points as the initial centroids

for _ in range(100): # Maximum iterations , we can also check for convergence instead of using a fixed number of iterations, _ means we are not using the loop variable
    clusters = [[] for _ in range(k)] # Create empty clusters for each centroid, 
                # simplified way of writing : clusters = []
                # for i in range(k):
                #     clusters.append([]) # Create empty clusters for each centroid, we are creating a list of empty lists, one for each cluster


    for point in X: # Assign points to the nearest centroid, point = each data point in X , example: point = [1, 2]
        
        
        distances = []
        for c in centroids:
            distances.append(np.linalg.norm(point - c)) # Calculate distance from point to each centroid and store in distances list, we are calculating the distance from the point to each centroid and storing it in a list called distances

        # np.linalg.norm(point - c) calculates the Euclidean distance between the point and each centroid, we are calculating the distance from the point to each centroid and storing it in a list called distances
        # simple way of writing : distances = []
        # for c in centroids:
        #     distances.append(np.linalg.norm(point - c)) # Calculate distance from point to each centroid and store in distances list, we are calculating the distance from the point to each centroid and storing it in a list called distances
        # example: if point = [1, 2] and centroids = [[1, 2], [5, 8]], then distances will be [0, 7.211102550927978] because the distance from [1, 2] to [1, 2] is 0 and the distance from [1, 2] to [5, 8] is 7.211102550927978
        # split np.linalg.norm(point - c) into two steps for better understanding:
        # diff = point - c # Calculate the difference between the point and the centroid, example: if point = [1, 2] and c = [1, 2], then diff will be [0, 0] because the difference between [1, 2] and [1, 2] is [0, 0]
        # distance = np.linalg.norm(diff) # Calculate the Euclidean distance from the point to the centroid, example: if diff = [0, 0], then distance will be 0 because the distance from [1, 2] to [1, 2] is 0
        
        cluster_index = np.argmin(distances) # Find the index of the nearest centroid, we are finding the index of the minimum distance in the distances list, which corresponds to the nearest centroid

        # np.argmin(distances) returns the index of the minimum value in the distances list, which corresponds to the nearest centroid, example: if distances = [0, 7.211102550927978], then np.argmin(distances) will return 0 because the minimum value in the distances list is 0 and it is at index 0
        clusters[cluster_index].append(point) # Assign the point to the cluster with the nearest centroid, we are finding the index of the minimum distance in the distances list and assigning the point to the corresponding cluster in the clusters list

        # example: if point = [1, 2] and centroids = [[1, 2], [5, 8]], then distances will be [0, 7.211102550927978] and np.argmin(distances) will return 0, so we will assign the point [1, 2] to cluster 0 in the clusters list

    new_centroids = [] # Update centroids by calculating the mean of each cluster, we are creating a new list called new_centroids to store the updated centroids after calculating the mean of each cluster
    for cluster in clusters:
        new_centroids.append(np.mean(cluster, axis=0)) # Calculate the mean of each cluster and append to new_centroids list, we are calculating the mean of each cluster and appending it to the new_centroids list, axis=0 means we are calculating the mean along the rows, which gives us the mean for each column (feature) in the cluster
        # example: if cluster = [[1, 2], [1.5, 1.8]], then np.mean(cluster, axis=0) will return [1.25, 1.9] because the mean of the first column (feature) is (1 + 1.5) / 2 = 1.25 and the mean of the second column (feature) is (2 + 1.8) / 2 = 1.9

    new_centroids = np.array(new_centroids) # Convert new_centroids list to a numpy array for easier comparison, we are converting the new_centroids list to a numpy array so that we can easily compare it with the old centroids using np.all() function

    if np.all(centroids == new_centroids): # Check for convergence (if centroids do not change), we are checking if the old centroids and the new centroids are the same using np.all() function, which returns True if all elements of the array are True, meaning that the centroids have converged and we can stop the algorithm
        break

    centroids = new_centroids # Update centroids for the next iteration, we are updating the centroids variable with the new centroids for the next iteration of the algorithm

print("Centroids:")
print(centroids)

for i, cluster in enumerate(clusters): # other way of writing : for i in range(len(clusters)):

    print(f"Cluster {i+1}: {cluster}") # Print each cluster with its corresponding points, we are printing each cluster with its corresponding points, example: if clusters = [[[1, 2], [1.5, 1.8]], [[5, 8], [8, 8], [1, 0.6], [9, 11]]], then we will print:
# Centroids:
# [[1.25 1.9 ]  
#  [5.75 7.15]]
# Cluster 1: [[1, 2], [1.5, 1.8]]
# Cluster 2: [[5, 8], [8, 8], [1, 0.6], [9, 11]]



# Final short program :
# Final short program :
# import numpy as np

# X = np.array([
#       [1, 2], 
#       [1.5, 1.8],
#       [5, 8], 
#       [8, 8], 
#       [1, 0.6], 
#       [9, 11]
# ])

# k = 2

# centroids = X[:k]

# for _ in range(100):
#     clusters = []
#     for i in range(k):
#         clusters.append([])

#     for point in X:
#         distances = []
#         for c in centroids:   
#             distances.append(np.linalg.norm(point - c))
#         cluster_index = np.argmin(distances)
#         clusters[cluster_index].append(point)

#     new_centroids = []
#     for cluster in clusters:
#         new_centroids.append(np.mean(cluster, axis=0))

#     new_centroids = np.array(new_centroids)

#     if np.all(centroids == new_centroids):
#         break

#     centroids = new_centroids

# print("Centroids:")
# print(centroids)

# for i in range(len(clusters)) :
#     print(f"Cluster {i+1}:")
#     for point in cluster:
#         print(point.tolist())

import matplotlib.pyplot as plt

for i  in range(k):
    cluster_points = np.array(clusters[i])

    plt.scatter(
        cluster_points[:,0],
        cluster_points[:,1],
        label=f'Cluster{i+1}'
    )

    plt.scatter(
        centroids[:,0],
        centroids[:,1],
        marker="X",
        label = 'Centroids'
    )

    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title("K-Means Clustering")
    plt.legend()
    plt.show()