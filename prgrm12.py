import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score


# Load  dataset
data=pd.read_csv("boston.csv")
print(data.head())

#convert price into  categories
data["price_category"]=data["MEDV"].apply(lambda x: 1 if x>25 else 0)

X= data.drop(["MEDV","price_category"],axis=1)
y=data["price_category"]

#split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)


# Knn classifier
knn=KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train,y_train)

# Predict the target variable for the training data
y_pred=knn.predict(X_test)

print("Accuracy :",accuracy_score(y_test,y_pred))