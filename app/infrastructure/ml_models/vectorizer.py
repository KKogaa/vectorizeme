from app.domain.ml_models import VectorizerInterface
from PIL import Image
from transformers import AutoProcessor, CLIPModel
from typing import List
from fastapi import HTTPException


class Vectorizer(VectorizerInterface):
    def __init__(self):
        self.model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
        self.processor = AutoProcessor.from_pretrained(
            "openai/clip-vit-base-patch32"
        )

    async def image_to_vector(self, image: any) -> List[float]:
        try:
            image = Image.open(image)
            inputs = self.processor(
                images=image, return_tensors="pt", padding=True
            )
            image_features = self.model.get_image_features(**inputs)

            return image_features.tolist()
        except Exception as e:
            raise HTTPException(
                status_code=500, detail="Failed to process image"
            )

    async def text_to_vector(self, text: str):
        try:
            inputs = self.processor(
                text=[text], return_tensors="pt", padding=True
            )
            text_features = self.model.get_text_features(**inputs)

            return text_features.tolist()
        except Exception as e:
            raise HTTPException(
                status_code=500, detail="Failed to process text"
            )
