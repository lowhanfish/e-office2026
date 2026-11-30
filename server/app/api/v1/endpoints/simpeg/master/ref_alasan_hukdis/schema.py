from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
from typing import List, Optional


class RefAlasanHukdisResponse(BaseModel):
    id : str
    kode : str
    nama : str
    keterangan : Optional[str] = None
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefAlasanHukdisCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=32)
    nama : str = Field(min_length=1, max_length=500)
    keterangan : Optional[str] = Field(default=None, max_length=20)

    @field_validator("keterangan", mode="before")
    @classmethod
    def kosong_jadi_null(cls, value):
        return value or None


class RefAlasanHukdisResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefAlasanHukdisResponse]
