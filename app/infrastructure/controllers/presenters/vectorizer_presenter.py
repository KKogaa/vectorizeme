from typing import List
from app.domain.models import Content


class VectorizerPresenter:
    vector: List[float]
    url: str
    text: str

    def __init__(self, content: Content):
        self.vector = content.vector
        self.url = content.url
        self.text = content.text
