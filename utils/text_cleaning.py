import re

def clean_text(text: str) -> str:
    polluants = r'\b(blanc|blanche|noir|noire|bleu|rouge|surface|fond|plan|debout|assis|avec|sur|dans|une|des|est|écologique|paire|photo|stock|dessus|vierge|étiquette|box|in)\b'
    cleaned = re.sub(polluants, '', text, flags=re.IGNORECASE).strip()
    return cleaned
