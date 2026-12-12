import os
import cv2
import numpy as np

from sklearn.model_selection import train_test_split

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D
from tensorflow.keras.layers import Flatten, Dense
from tensorflow.keras.utils import to_categorical

# DATASET PATH
DATA_PATH = r"C:\Users\parva\Desktop\Data Sciecnce\Indian-Traffic Sign-Dataset\Images"

# IMAGE SIZE
IMG_SIZE = 32

images = []
labels = []

# LOAD DATASET
for label in os.listdir(DATA_PATH):

    folder_path = os.path.join(DATA_PATH, label)

    # Skip non-folder files
    if not os.path.isdir(folder_path):
        continue

    for image_name in os.listdir(folder_path):

        image_path = os.path.join(folder_path, image_name)

        # Read image
        img = cv2.imread(image_path)

        # Skip invalid images
        if img is None:
            continue

        # CONVERT TO GRAYSCALE
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Resize image
        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

        # Store image and label
        images.append(img)

        labels.append(int(label))

# CONVERT TO NUMPY
X = np.array(images)
y = np.array(labels)

# NORMALIZE
X = X / 255.0

# RESHAPE FOR CNN
X = X.reshape(-1, 32, 32, 1)

# ONE HOT ENCODING
y = to_categorical(y)

# TRAIN TEST SPLIT
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Dataset Loaded Successfully")

# BUILD BETTER CNN MODEL
model = Sequential()

model.add(Conv2D(32,
                 (3,3),
                 activation='relu',
                 input_shape=(32,32,1)))

model.add(MaxPooling2D((2,2)))

model.add(Conv2D(64,
                 (3,3),
                 activation='relu'))

model.add(MaxPooling2D((2,2)))

model.add(Conv2D(128,
                 (3,3),
                 activation='relu'))

model.add(MaxPooling2D((2,2)))

model.add(Flatten())

model.add(Dense(256,
                activation='relu'))

model.add(Dense(y.shape[1],
                activation='softmax'))

# COMPILE MODEL
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# TRAIN MODEL
model.fit(X_train,
          y_train,
          epochs=25,
          batch_size=32,
          validation_data=(X_test, y_test))

# SAVE MODEL
model.save("traffic_sign_model.h5")

print("Model Trained Successfully")