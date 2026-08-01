from pathlib import Path
from fluff.model.request import RequestModel
from pydantic import BaseModel, Field


class Collection(BaseModel):
    name: str
    requests: list[RequestModel] = Field(default_factory=list)
    collections: list[Collection] = Field(default_factory=list)
    documentation: str | None
    path: Path
