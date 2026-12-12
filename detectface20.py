import cv2
#using the model fac_model.yml and labels.pickel to detect face in webcam
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("face_model.yml")
import pickle
with open("labels.pickle", "rb") as f:
    label_map = pickle.load(f)
cap = cv2.VideoCapture(0)
while True:
    ret , frame = cap.read()
    if not ret:
        break
    # gray = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = cv2.CascadeClassifier("haarcascade_frontalface_default.xml").detectMultiScale(gray,scaleFactor=1.1,minNeighbors=5) 
    for(x, y, w, h) in faces:
        face_img =gray[y:y+h, x:x+w]
        face_img =cv2.resize(face_img, (200,200))
        id_, confidence = recognizer.predict(face_img)
        if confidence < 100: #lower is  better
            name = label_map[str(id_)]
            cv2.putText(frame, name, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX,1, (0,255,0),2)
        else:
            cv2.putText(frame, "unknown", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255),2)
        cv2.rectangle(frame, (x,y), (x+w, y+h), (255,0,0), 2)
    cv2.imshow("Face Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
cap.release
cv2.destroyAllWindows()