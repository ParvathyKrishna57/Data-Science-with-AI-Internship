import cv2
import numpy as np
from tensorflow.keras.models import load_model
model = load_model(
    r"C:\Users\parva\Desktop\Data Sciecnce\traffic_sign_model.h5"
)
classes = {
    0: "Speed Limit",
    1: "Stop",
    2: "No Entry",
    3: "Turn Right"
}
IMG_SIZE = 32
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Cannot open camera")
    exit()
while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to capture frame")
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    img = cv2.resize(gray, (IMG_SIZE, IMG_SIZE))
    img = img.astype("float32") / 255.0
    img = np.expand_dims(img, axis=-1)
    img = np.expand_dims(img, axis=0)
    prediction = model.predict(img, verbose=0)
    class_id = np.argmax(prediction)
    confidence = np.max(prediction)
    label = classes.get(class_id, "Unknown Sign")
    text = f"{label} : {confidence:.2f}"
    cv2.putText(
        frame,
        text,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )
    cv2.imshow("Traffic Sign Recognition", frame)
    key = cv2.waitKey(1)
    if key == 27:
        break
cap.release()

cv2.destroyAllWindows()