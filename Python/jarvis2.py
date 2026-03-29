import speech_recognition as sr
import webbrowser
import pyttsx3
 
rr=sr.Recognizer()
e=pyttsx3.init()
def speak(text):
    e.say(text)
    e.runAndwait()
    if __name__=="__main__":
        speak("Initialionn jarvis....")    

    while True:
        r=sr.Recognizer()
        print("reeconizing")  
        try:
            with sr.Microphone() as source :
               print("listing")
               audio=r.listen(source,timeout=2) 
            
       
            c=r.recognize_amazon(audio)
            print(c)           
        except sr.UnknownValueError:
            print("spnix could not uderstand audio")
        except Exception as re:
            print("spnix error; {0}".format(e))

