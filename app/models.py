from pydantic import BaseModel, HttpUrl
from typing import Optional, List
from datetime import datetime

class NewsItem(BaseModel):
    source_key: str
    source_title: str
    title: str
    link: HttpUrl
    published: datetime
    summary: Optional[str] = None
    tags: Optional[List[str]] = None
