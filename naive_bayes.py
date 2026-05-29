import pandas as pd
# Naive Bayes is a simple probabilistic classifier based on Bayes' theorem with the assumption of independence between features. It is commonly used for classification tasks in machine learning, especially for text classification and spam detection. The code below implements a Naive Bayes classifier from scratch using Python and the pandas library to handle data manipulation.
df = pd.read_csv("data.csv") # We are using the pandas library to read a CSV file named "data.csv" and store its contents in a DataFrame called df. This DataFrame will allow us to easily manipulate and analyze the data for our Naive Bayes classification task. The CSV file is expected to contain the features and target variable that we will use to train our Naive Bayes model.

features = df.columns[:-1] # We are creating a variable called features that contains the names of all the columns in the DataFrame df except for the last column. This is done by using df.columns to get all column names and slicing it with [:-1] to exclude the last column, which is typically the target variable in a classification task. The features variable will be used to identify which columns in the DataFrame are the input features for training our Naive Bayes model.
target = df.columns[-1] # We are creating a variable called target that contains the name of the last column in the DataFrame df. This is done by using df.columns to get all column names and accessing the last element with [-1]. The target variable will be used to identify which column in the DataFrame is the target variable (the class label) that we want to predict using our Naive Bayes model.

def train(df): # The train function is responsible for training the Naive Bayes model using the data in the DataFrame df. It calculates the prior probabilities of each class and the likelihood of each feature value given the class. The function returns a model, which is a dictionary containing the prior probabilities and likelihoods for each class and feature. This model will be used later to make predictions on new data samples.
    model = {} # We are initializing an empty dictionary called model that will be used to store the prior probabilities and likelihoods for each class and feature in the Naive Bayes model. As we calculate the probabilities during the training process, we will populate this dictionary with the relevant information for each class and feature, which will allow us to make predictions on new data samples using the predict function.
    classes = df[target].unique() # We are creating a variable called classes that contains the unique class labels from the target column of the DataFrame df. This is done by accessing the target column using df[target] and then calling the unique() method to get the distinct class labels present in that column. The classes variable will be used to iterate through each class label during the training process to calculate the prior probabilities and likelihoods for each class in the Naive Bayes model.

    for c in classes: # We are iterating over each unique class label in the classes variable using a for loop. The variable c represents the current class label in each iteration. This loop allows us to calculate the prior probabilities and likelihoods for each class in the Naive Bayes model by processing the subset of the DataFrame that corresponds to each class label.
        subset = df[df[target] == c]
        model[c] = {}
        model[c]['prior'] = len(subset) / len(df)

        for feature in features:
            counts = subset[feature].value_counts().to_dict() # We are calculating the counts of each unique value for the current feature in the subset of the DataFrame that corresponds to the current class label c. This is done by accessing the feature column in the subset using subset[feature], then calling value_counts() to get the count of each unique value, and finally converting it to a dictionary with to_dict(). The resulting counts variable will contain a dictionary where the keys are the unique values of the feature and the values are their corresponding counts in the subset, which will be used to calculate the likelihoods for each feature value given the class.
            total = len(subset) # We are calculating the total number of samples in the subset of the DataFrame that corresponds to the current class label c. This is done by using len(subset), which returns the number of rows in the subset. The total variable will be used as the denominator when calculating the likelihoods for each feature value given the class, as it represents the total number of samples that belong to that class.
            model[c][feature] = {} # We are initializing an empty dictionary for the current feature in the model dictionary under the current class label c. This will allow us to store the likelihoods for each unique value of the feature given the class. As we calculate the likelihoods for each feature value, we will populate this dictionary with the corresponding probabilities, which will be used later in the predict function to make predictions based on new data samples.
            for val in df[feature].unique():
                model[c][feature][val] = counts.get(val, 0) / total # We are calculating the likelihood of each unique value of the current feature given the current class label c. This is done by using counts.get(val, 0) to retrieve the count of the value val from the counts dictionary (which contains the counts of each unique value for the feature in the subset), and if the value is not present in the counts dictionary, it defaults to 0. We then divide this count by total (the total number of samples in the subset) to get the likelihood probability. This likelihood is stored in the model dictionary under model[c][feature][val], which will be used later in the predict function to calculate the probability of a new data sample belonging to class c based on its feature values.

    return model

def predict(model, sample): # The predict function is responsible for making predictions on new data samples using the trained Naive Bayes model. It takes the model and a sample (a dictionary of feature values) as input and returns the predicted class label based on the highest probability calculated by the model.
    probs = {}

    for c in model:
        prob = model[c]['prior']
        for feature in sample:
            prob *= model[c][feature].get(sample[feature], 0)
        probs[c] = prob

    return max(probs, key=probs.get)

model = train(df)

sample = {
    'Outlook': 'Sunny',
    'Temperature': 'Cool',
    'Humidity': 'High',
    'Wind': 'Strong'
}

result = predict(model, sample)

print("Prediction:", result)