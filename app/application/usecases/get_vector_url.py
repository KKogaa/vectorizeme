from app.domain.ml_models import VectorizerInterface
from app.domain.models import Content

from typing import List


class GetVectorUrl:
    def __init__(self, vectorizer: VectorizerInterface):
        self.vectorizer = vectorizer

    async def execute(self, url: str) -> Content:
        vector: List[float] = await self.vectorizer.url_to_vector(url=url)

        content = Content()
        content.url = url
        content.vector = vector

        return content
