import cv2
from PIL import Image
from transformers import pipeline

classifier = pipeline(
    "image-classification",
    model="microsoft/resnet-50"
)
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()

    if not ret:
        break
    image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    pil_image = Image.fromarray(image)
    results = classifier(pil_image)

    label = results[0]['label']
    score = results[0]['score']
    text = f"{label} : {score:.2f}"

    cv2.putText(frame,
                text,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2)

    cv2.imshow("Traffic Signal Recognition", frame)

    # Press q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()