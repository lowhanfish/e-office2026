from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import List, Optional


class RefJnsPenghargaanResponse(BaseModel):
    id : str
    kode : str
    nama : str
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefJnsPenghargaanCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=3)
    nama : str = Field(min_length=1, max_length=100)


class RefJnsPenghargaanResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefJnsPenghargaanResponse]
