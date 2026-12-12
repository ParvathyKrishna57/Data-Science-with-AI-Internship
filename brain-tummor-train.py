import cv2
import os
import numpy as np
import matplotlib.pyplot as plt

from tensorflow.keras.utils import to_categorical
from tensorflow.keras.layers import Conv2D
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import Flatten
from tensorflow.keras.layers import MaxPooling2D
from tensorflow.keras.models import Sequential

from sklearn.model_selection import train_test_split

# ==========================================
# DATASET PATH
# ==========================================
DATA_PATH = r"C:\Users\parva\Desktop\Data Sciecnce\BrainTumorDataset\Brain Tumor Data Set\Brain Tumor Data Set"
# ==========================================
# IMAGE SIZE
# ==========================================
IMG_SIZE = 32

# ==========================================
# DATA HOLDERS
# ==========================================
images = []
labels = []

# ==========================================
# CHECK DATASET
# ==========================================
if not os.path.exists(DATA_PATH):
    print("Dataset path not found!")
    exit()

print("Folders Found:")
print(os.listdir(DATA_PATH))

# ==========================================
# LOAD DATASET
# ==========================================
for label in os.listdir(DATA_PATH):

    folder_path = os.path.join(DATA_PATH, label)

    if not os.path.isdir(folder_path):
        continue

    for image_name in os.listdir(folder_path):

        image_path = os.path.join(folder_path, image_name)

        try:
            # READ IMAGE
            img = cv2.imread(image_path)

            if img is None:
                print("Failed:", image_path)
                continue

            # CONVERT TO GRAYSCALE
            img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            # RESIZE
            img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

            # NORMALIZE
            img = img / 255.0

            images.append(img)

            # LABELS
            if label.lower() in ["yes", "tumor"]:
                labels.append(1)
            else:
                labels.append(0)

        except Exception as e:
            print("Error:", e)

# ==========================================
# CHECK IMAGES
# ==========================================
print("Total Images:", len(images))

if len(images) == 0:
    print("No images loaded!")
    exit()

# ==========================================
# CONVERT TO NUMPY
# ==========================================
X = np.array(images)
y = np.array(labels)

# RESHAPE
X = X.reshape(-1, IMG_SIZE, IMG_SIZE, 1)

# ONE HOT ENCODING
y = to_categorical(y, num_classes=2)

# ==========================================
# SPLIT DATASET
# ==========================================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training Images:", len(X_train))
print("Testing Images:", len(X_test))

# ==========================================
# BUILD CNN MODEL
# ==========================================
model = Sequential([
    
    Conv2D(
        32,
        (3, 3),
        activation="relu",
        input_shape=(IMG_SIZE, IMG_SIZE, 1)
    ),

    MaxPooling2D((2, 2)),

    Conv2D(
        64,
        (3, 3),
        activation="relu"
    ),

    MaxPooling2D((2, 2)),

    Flatten(),

    Dense(64, activation="relu"),

    Dense(2, activation="softmax")
])

# ==========================================
# COMPILE MODEL
# ==========================================
model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

# ==========================================
# MODEL SUMMARY
# ==========================================
model.summary()

# ==========================================
# TRAIN MODEL
# ==========================================
print("\n--- Starting Training ---")

history = model.fit(
    X_train,
    y_train,
    epochs=10,
    batch_size=32,
    validation_split=0.1
)

# ==========================================
# EVALUATE MODEL
# ==========================================
print("\n--- Evaluating on Test Dataset ---")

test_loss, test_acc = model.evaluate(
    X_test,
    y_test,
    verbose=1
)

print(f"\nTest Accuracy: {test_acc * 100:.2f}%")
print(f"Test Loss: {test_loss:.4f}")

# ==========================================
# SAVE MODEL
# ==========================================
model.save("brain_tumor_model.h5")

print("Model Saved Successfully")

# ==========================================
# PLOT TRAINING HISTORY
# ==========================================
plt.figure(figsize=(12, 4))

# ACCURACY GRAPH
plt.subplot(1, 2, 1)

plt.plot(history.history["accuracy"], label="Train Accuracy")
plt.plot(history.history["val_accuracy"], label="Val Accuracy")

plt.title("Model Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.legend()

# LOSS GRAPH
plt.subplot(1, 2, 2)

plt.plot(history.history["loss"], label="Train Loss")
plt.plot(history.history["val_loss"], label="Val Loss")

plt.title("Model Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()

plt.show()