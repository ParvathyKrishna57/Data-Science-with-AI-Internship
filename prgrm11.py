import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Load the iris dataset
iris = load_iris()
#print(iris.data)
#print(iris.target)
#print(iris.feature_names)
#print(iris.target_names)
# Create a DataFrame from the iris dataset
data = pd.DataFrame(data=iris.data, columns=iris.feature_names)
#print(data.head())
# Add the target variable to the DataFrame
data['target'] = iris.target
print(data.head())

x = data.iloc[:, :-1].values
y = data.iloc[:, -1].values

print(x)
print(y)




# Knn classifier
from sklearn.neighbors import KNeighborsClassifier
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(x,y)

# Predict the target variable for the training data
# x_trest=np.array([[5.9,3,5.1,0.4]])
# result=knn.predict(x_trest)
# print(result)

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2,random_state=20)

lr=LinearRegression()
lr.fit(x_train,y_train)
x_trest=np.array([[5.1, 3.5, 1.4, 0.2]])
y_pred=lr.predict(x_test)
print(y_pred)

#accuracy
from sklearn.metrics import accuracy_score
y_pred_test=lr.predict(x_test)
y_pred_test=np.round(y_pred_test)
accuracy=accuracy_score(y_test,y_pred_test)
print(accuracy)