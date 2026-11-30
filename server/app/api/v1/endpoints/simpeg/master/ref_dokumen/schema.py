from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
from typing import List, Optional


class RefDokumenResponse(BaseModel):
    id : str
    kode : str
    document : str
    layanan_nama : str
    file_type : Optional[str] = None
    link_proses : Optional[str] = None
    mandatory : Optional[bool] = None
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefDokumenCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=10)
    document : str = Field(min_length=1, max_length=150)
    layanan_nama : str = Field(min_length=1, max_length=100)
    file_type : Optional[str] = Field(default=None, max_length=5)
    link_proses : Optional[str] = Field(default=None, max_length=255)
    mandatory : Optional[bool] = None

    @field_validator("file_type", "link_proses", mode="before")
    @classmethod
    def kosong_jadi_null(cls, value):
        return value or None


class RefDokumenResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefDokumenResponse]
