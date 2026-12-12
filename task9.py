import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier

iris = load_iris()

data = pd.DataFrame(data=iris.data, columns=iris.feature_names)
data['target'] = iris.target

x = data.iloc[:, :-1].values
y = data.iloc[:, -1].values

knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(x, y)

# Multiple test data
x_test = np.array([
    [5.1, 3.5, 1.4, 0.2],
    [6.0, 2.9, 4.5, 1.5],
    [6.4, 2.8, 5.6, 2.2],
    [6.5, 3, 2.5, 1]
])

predictions = knn.predict(x_test)
print(predictions)

# Simple plot
plt.scatter(x[:,0], x[:,1], c=y)
plt.scatter(x_test[:,0], x_test[:,1], c=predictions)

plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")

plt.show()

