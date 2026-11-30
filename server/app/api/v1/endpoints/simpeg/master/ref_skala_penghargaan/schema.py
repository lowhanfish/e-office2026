from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import List, Optional


class RefSkalaPenghargaanResponse(BaseModel):
    id : str
    kode : str
    nama : str
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefSkalaPenghargaanCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=2)
    nama : str = Field(min_length=1, max_length=50)


class RefSkalaPenghargaanResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefSkalaPenghargaanResponse]
