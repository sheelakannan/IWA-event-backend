from gtts import gTTS

def text_to_speech(text, path, lang="en"):
    tts = gTTS(text=text, lang=lang)
    tts.save(path)
    return path
