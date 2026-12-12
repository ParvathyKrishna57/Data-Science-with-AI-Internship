import nltk
from nltk.stem import WordNetLemmatizer
lemmatizer = WordNetLemmatizer()

import pickle
import numpy as np
import json
import random

from keras.models import load_model
import speech_recognition as sr
import pyttsx3


# Load model and files
model = load_model('chatbot_model.h5')

intents = json.loads(open('intents.json').read())
words = pickle.load(open('words.pkl', 'rb'))
classes = pickle.load(open('classes.pkl', 'rb'))

# Text to Speech setup
engine = pyttsx3.init()

# Speech Recognition setup
r = sr.Recognizer()


def clean_up_sentence(sentence):
    sentence_words = nltk.word_tokenize(sentence)
    sentence_words = [lemmatizer.lemmatize(word.lower()) for word in sentence_words]
    return sentence_words


# Return bag of words array
def bow(sentence, words, show_details=True):
    sentence_words = clean_up_sentence(sentence)

    bag = [0] * len(words)

    for s in sentence_words:
        for i, w in enumerate(words):
            if w == s:
                bag[i] = 1
                if show_details:
                    print("found in bag: %s" % w)

    return np.array(bag)


def predict_class(sentence, model):
    p = bow(sentence, words, show_details=False)

    res = model.predict(np.array([p]))[0]

    ERROR_THRESHOLD = 0.25

    results = [[i, r] for i, r in enumerate(res) if r > ERROR_THRESHOLD]

    results.sort(key=lambda x: x[1], reverse=True)

    return_list = []

    for r in results:
        return_list.append({
            "intent": classes[r[0]],
            "probability": str(r[1])
        })

    return return_list


def getResponse(ints, intents_json):
    tag = ints[0]['intent']

    list_of_intents = intents_json['intents']

    for i in list_of_intents:
        if i['tag'] == tag:
            result = random.choice(i['responses'])
            break

    return result


def chatbot_response(msg):
    ints = predict_class(msg, model)
    res = getResponse(ints, intents)
    return res


# # Main voice chatbot loop
# while True:

#     with sr.Microphone() as source:
#         print("Speak now...")
#         r.adjust_for_ambient_noise(source)
#         audio = r.listen(source)

#     try:
#         message = r.recognize_google(audio)

#         print("You:", message)

#         if message.lower() == "quit":
#             print("Chatbot: Goodbye!")
#             engine.say("Goodbye")
#             engine.runAndWait()
#             break

#         response = chatbot_response(message)

       

#         # Speak response
#         engine.say(response)
#         engine.runAndWait()
       
#         print("Chatbot:", response)

#     except sr.UnknownValueError:
#         print("Could not understand audio")

#     except sr.RequestError:
#         print("Internet connection error")

from gtts import gTTS
from playsound import playsound
import os

# Function for speaking
def speak(text):

    tts = gTTS(text=text, lang='en')

    tts.save("voice.mp3")

    playsound("voice.mp3")

    os.remove("voice.mp3")


# Main voice chatbot loop
while True:

    try:

        with sr.Microphone() as source:

            print("Speak now...")

            r.adjust_for_ambient_noise(source)

            audio = r.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

        # Speech to text
        message = r.recognize_google(audio)

        print("You:", message)

        # Exit
        if message.lower() == "quit":

            print("Chatbot: Goodbye!")

            speak("Goodbye")

            break

        # Chatbot response
        response = chatbot_response(message)

        print("Chatbot:", response)

        # Text to speech
        speak(response)

    except sr.UnknownValueError:

        print("Could not understand audio")

        speak("Please say that again")

    except sr.RequestError:

        print("Internet connection error")

        speak("Internet connection error")

    except Exception as e:

        print("Error:", e)

        speak("Some error occurred")