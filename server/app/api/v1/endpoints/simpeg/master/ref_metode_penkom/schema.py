from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
from typing import List, Optional


class RefMetodePenkomResponse(BaseModel):
    id : str
    kode : str
    nama : str
    peraturan : Optional[str] = None
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefMetodePenkomCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=2)
    nama : str = Field(min_length=1, max_length=100)
    peraturan : Optional[str] = Field(default=None, max_length=100)

    @field_validator("peraturan", mode="before")
    @classmethod
    def kosong_jadi_null(cls, value):
        return value or None


class RefMetodePenkomResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefMetodePenkomResponse]
