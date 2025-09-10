from googletrans import Translator

def translate_text(text, target_lang="en"):
    t = Translator()
    return t.translate(text, dest=target_lang).text
