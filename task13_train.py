import cv2
import os
import numpy as np
import pickle

def train_model(data_path, limit=100):
    faces = []
    labels = []
    label_map = {}
    label_id = 0

    for emotion in os.listdir(data_path):
        folder = os.path.join(data_path, emotion)

        if not os.path.isdir(folder):
            continue

        label_map[label_id] = emotion
        print(f"Loading {emotion}...")

        files = os.listdir(folder)[:limit] 
        count = 0
        for file in files:
            img_path = os.path.join(folder, file)

            img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue

            faces.append(img)
            labels.append(label_id)

            count += 1
            if count % 20 == 0:
                print(f"{emotion}: {count} images loaded")

        print(f"{emotion}: {count} images total")
        label_id += 1

    print("Training model...")

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(labels))

    recognizer.save("emotion_model.yml")

    with open("labels.pickle", "wb") as f:
        pickle.dump(label_map, f)

    print("Training completed!")


if __name__ == "__main__":
    train_model("processed_dataset", limit=100)