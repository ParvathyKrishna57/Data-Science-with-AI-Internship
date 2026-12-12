import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
data = pd.read_csv("diabetes.csv")
X = data.drop("diabetes", axis=1)   
y = data["diabetes"]                
# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
# Train model
lr= LinearRegression()
lr.fit(X_train, y_train)
predictions = lr.predict(X_test)
print(predictions)