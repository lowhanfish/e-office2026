from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
from typing import List, Optional


class RefJnsKursusResponse(BaseModel):
    id : str
    kode : str
    nama : str
    kode_cepat : Optional[str] = None
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefJnsKursusCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=32)
    nama : str = Field(min_length=1, max_length=150)
    kode_cepat : Optional[str] = Field(default=None, max_length=10)

    @field_validator("kode_cepat", mode="before")
    @classmethod
    def kosong_jadi_null(cls, value):
        return value or None


class RefJnsKursusResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefJnsKursusResponse]
