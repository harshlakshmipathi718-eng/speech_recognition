import speech_recognition as sr

recognizer =sr.Recognizer()
with sr.Microphone() as  source:
    print ("Callibrating for background noise....please wait")
    recognizer.adjust_for_ambient_noise(source,duration=1)
    print("speak something")
    audio=recognizer.listen(source)
    try:
        text=recognizer.recognize_google(audio,language="en-US")
        print("You said:",text)
    except sr.UnknownValueError:
        print("Cpuld not understand the audio")
    except sr.requestError as e:
        print("unavailabel:",e)
