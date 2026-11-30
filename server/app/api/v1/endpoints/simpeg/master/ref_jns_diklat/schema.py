from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
from typing import List, Optional


class RefJnsDiklatResponse(BaseModel):
    id : str
    kode : str
    nama : str
    jenis_kursus_sertipikat : Optional[str] = None
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefJnsDiklatCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=3)
    nama : str = Field(min_length=1, max_length=150)
    jenis_kursus_sertipikat : Optional[str] = Field(default=None, max_length=1)

    @field_validator("jenis_kursus_sertipikat", mode="before")
    @classmethod
    def kosong_jadi_null(cls, value):
        return value or None


class RefJnsDiklatResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefJnsDiklatResponse]
