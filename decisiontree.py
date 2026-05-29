import pandas as pd
import math
from collections import Counter

# Read CSV file
df = pd.read_csv("data.csv")

# Convert to list
data = df.values.tolist()

# Feature names
features = list(df.columns[:-1])


# Entropy Calculation
def entropy(data):

    labels = [row[-1] for row in data]

    total = len(labels)

    count = Counter(labels)

    ent = 0

    for c in count.values():

        p = c / total

        ent -= p * math.log2(p)

    return ent


# Information Gain
def info_gain(data, col):

    total_entropy = entropy(data)

    values = set([row[col] for row in data])

    weighted_entropy = 0

    for v in values:

        subset = [row for row in data if row[col] == v]

        p = len(subset) / len(data)

        weighted_entropy += p * entropy(subset)

    return total_entropy - weighted_entropy


# Find Best Attribute
def best_attr(data):

    gains = [] # List to store information gain for each attribute
    for col in range(len(data[0]) - 1): # Loop through each column except the last one (which is the label)

        gains.append(info_gain(data, col))

    return gains.index(max(gains))


# Build Tree
def build_tree(data, features):

    labels = []
    for row in data:
        labels.append(row[-1]) # Extract the label (last column) from each row and store it in the labels list

    # If all labels same
    if labels.count(labels[0]) == len(labels): # Check if all labels in the list are the same by counting the occurrences of the first label and comparing it to the total number of labels
        return labels[0]

    # If no features left
    if len(features) == 0: # Check if there are no features left to split on
        return Counter(labels).most_common(1)[0][0]

    best = best_attr(data)

    root = features[best]

    tree = {root: {}}

    values = set([row[best] for row in data])

    for v in values:

        subset = []

        for row in data:

            if row[best] == v:

                reduced = row[:best] + row[best+1:]

                subset.append(reduced)

        new_features = features[:best] + features[best+1:]

        tree[root][v] = build_tree(subset, new_features)

    return tree


# Create Tree
tree = build_tree(data, features)

# Print Tree
print("\nDecision Tree:\n") #   Header for the decision tree output

print(tree) # Print the decision tree structure