from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import List, Optional


class RefKategoriWasdalResponse(BaseModel):
    id : str
    kode : str
    nama : str
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefKategoriWasdalCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=36)
    nama : str = Field(min_length=1, max_length=100)


class RefKategoriWasdalResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefKategoriWasdalResponse]
