import speech_recognition as sr
import pyttsx3

# Text to Speech setup
engine = pyttsx3.init()

students = {}

while True:
    name = input("Enter student name: ")
    age = int(input("Enter age: "))
    mark1 = int(input("Enter mark 1: "))
    mark2 = int(input("Enter mark 2: "))
    mark3 = int(input("Enter mark 3: "))

    total = mark1 + mark2 + mark3

    students[name] = {
        "age": age,
        "mark1": mark1,
        "mark2": mark2,
        "mark3": mark3,
        "total": total
    }

    choice = input("Do you want to exit? (yes/no): ").lower()

    if choice == "yes":
        break

# Speech to Text
r = sr.Recognizer()

with sr.Microphone() as source:
    print("Speak the student name to search...")
    engine.say("Speak the student name to search")
    engine.runAndWait()

    audio = r.listen(source)

try:
    search_name = r.recognize_google(audio, language="en-IN")
    print("You said:", search_name)

    # Search student
    if search_name in students:
        details = students[search_name]

        output = f"""
        Name: {search_name}
        Age: {details['age']}
        Total Marks: {details['total']}
        """

        print(output)

        # Text to Speech output
        engine.say(output)
        engine.runAndWait()

    else:
        print("Student not found!")
        engine.say("Student not found")
        engine.runAndWait()

except:
    print("Could not understand audio")
    engine.say("Could not understand audio")
    engine.runAndWait()