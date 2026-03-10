import speech_recognition as sr

def get_voice_input():
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source, timeout=5)

        text = r.recognize_google(audio)
        return text

    except sr.UnknownValueError:
        return "Sorry, I could not understand your voice."

    except sr.RequestError:
        return "Speech recognition service is unavailable."

    except Exception as e:
        return f"Voice Error: {str(e)}"
