from abc import ABC, abstractmethod


class VectorizerInterface(ABC):
    @abstractmethod
    async def url_to_vector(self, url: str):
        raise NotImplementedError

    @abstractmethod
    async def text_to_vector(self, text: str):
        raise NotImplementedError
