import cv2
import os
import numpy as np

from tensorflow.keras.utils import to_categorical
from sklearn.model_selection import train_test_split

# =========================
# DATASET PATH
# =========================
DATA_PATH = r"C:\Users\parva\Desktop\Data Sciecnce\BrainTumorDataset\Brain Tumor Data Set\Brain Tumor Data Set"

IMG_SIZE = 32

images = []
labels = []

print("Folders Found:")
print(os.listdir(DATA_PATH))

# =========================
# READ DATASET
# =========================
for label in os.listdir(DATA_PATH):

    folder_path = os.path.join(DATA_PATH, label)

    print("Checking Folder:", folder_path)

    if not os.path.isdir(folder_path):
        continue

    for image_name in os.listdir(folder_path):

        image_path = os.path.join(folder_path, image_name)

        print("Reading:", image_path)

        img = cv2.imread(image_path)

        if img is None:
            print("Failed:", image_path)
            continue

        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

        images.append(img)

        # LABELS
        if label.lower() in ["yes", "tumor"]:
            labels.append(1)
        else:
            labels.append(0)

print("Total Images Loaded:", len(images))
print("Total Labels:", len(labels))

# =========================
# CONVERT TO NUMPY
# =========================
X = np.array(images)
y = np.array(labels)

# CHECK EMPTY
if len(X) == 0:
    print("No images loaded")
    exit()

X = X / 255.0

X = X.reshape(-1, IMG_SIZE, IMG_SIZE, 1)

y = to_categorical(y)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Dataset Loaded Successfully")