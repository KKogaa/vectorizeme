from typing import List


class Content:
    raw_bytes: any
    url: str
    filename: str
    vector: List[float]
    sha: any
    text: str

    def __init__(
        self,
        raw_bytes: any = None,
        url: str = None,
        filename: str = None,
        vector: List[float] = None,
        sha: any = None,
        text: str = None,
    ):
        self.raw_bytes = raw_bytes
        self.url = url
        self.filename = filename
        self.vector = vector
        self.sha = sha
        self.text = text
