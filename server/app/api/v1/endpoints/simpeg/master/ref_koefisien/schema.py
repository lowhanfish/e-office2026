from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
from typing import List, Optional


class RefKoefisienResponse(BaseModel):
    id : str
    kode : str
    nama : str
    kriteria : float
    persentase : float
    keterangan : Optional[str] = None
    jenjang : Optional[str] = None
    jenjang_nama : Optional[str] = None
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefKoefisienCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=3)
    nama : str = Field(min_length=1, max_length=50)
    kriteria : float
    persentase : float
    keterangan : Optional[str] = Field(default=None, max_length=50)
    jenjang : Optional[str] = Field(default=None, max_length=5)

    @field_validator("keterangan", "jenjang", mode="before")
    @classmethod
    def kosong_jadi_null(cls, value):
        return value or None


class RefKoefisienResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefKoefisienResponse]
