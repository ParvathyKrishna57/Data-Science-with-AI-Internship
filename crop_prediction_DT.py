# IMPORT LIBRARIES
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report

# LOAD DATASET
df = pd.read_csv(
    r"C:\Users\parva\Desktop\Data Sciecnce\Crop_recommendation.csv"
)
# DISPLAY FIRST 5 ROWS
print(df.head())

# INPUT FEATURES
X = df.drop("label", axis=1)

# TARGET OUTPUT
y = df["label"]

# SPLIT DATASET
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# CREATE DECISION TREE MODEL
model = DecisionTreeClassifier(
    criterion="entropy",
    random_state=42
)

# TRAIN MODEL
model.fit(X_train, y_train)

# PREDICTION
y_pred = model.predict(X_test)

# ACCURACY
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy * 100)

# CLASSIFICATION REPORT
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

# -----------------------------------
# USER INPUT FOR CROP PREDICTION
# -----------------------------------

print("\nEnter Soil and Weather Conditions")

N = float(input("Nitrogen (N): "))
P = float(input("Phosphorus (P): "))
K = float(input("Potassium (K): "))
temperature = float(input("Temperature: "))
humidity = float(input("Humidity: "))
ph = float(input("pH Value: "))
rainfall = float(input("Rainfall: "))

# CREATE INPUT ARRAY
input_data = np.array([
    [N, P, K, temperature, humidity, ph, rainfall]
])

# PREDICT CROP
prediction = model.predict(input_data)

print("\nRecommended Crop:", prediction[0])