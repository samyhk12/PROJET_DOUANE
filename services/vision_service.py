from PIL import Image
from models.ai_models import load_ai_models

def image_to_description(image: Image.Image) -> str:
    processor, model = load_ai_models()
    inputs = processor(image.convert('RGB'), return_tensors="pt")
    out = model.generate(**inputs)
    description = processor.decode(out[0], skip_special_tokens=True)
    return description
