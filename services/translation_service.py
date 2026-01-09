from deep_translator import GoogleTranslator

def translate_to_fr(text: str) -> str:
    translator = GoogleTranslator(source='auto', target='fr')
    return translator.translate(text)
