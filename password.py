import sys
import speech_recognition as sr
import string
	
import pyttsx3

	





engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
print(voices[0].id)
engine.setProperty('voice', voices[1].id)



def speak(audio):
    engine.say(audio)
    print(audio)
    engine.runAndWait()

def takeCommand():
    r =sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        data1 = r.recognize_google(audio, language='en-in')
        print(f"user said :{data1}")
    except Exception as e:
        print("Say that again please...")
        return "none"
    return data1 


def Pass(pass_inp):
    password ="Amit chauhan"
    passs = str(pass_inp)

    if passs == password:
        speak("password matched")
        speak('welcom in the my world sir')
    else:
        speak('sorry sir , password is not matched please try again'  )
        sys.exit()

if __name__ == "__main__":

    speak("this particular devise is password procted, kindly provid the required password")
    speak("Enter the password: ")
    passs = input(" ")
    Pass(passs) 
