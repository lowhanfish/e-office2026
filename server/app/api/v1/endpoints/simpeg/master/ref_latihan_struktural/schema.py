from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
from typing import List, Optional


class RefLatihanStrukturalResponse(BaseModel):
    id : str
    kode : str
    nama : str
    eselon_level : Optional[str] = None
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefLatihanStrukturalCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=2)
    nama : str = Field(min_length=1, max_length=100)
    eselon_level : Optional[str] = Field(default=None, max_length=2)

    @field_validator("eselon_level", mode="before")
    @classmethod
    def kosong_jadi_null(cls, value):
        return value or None


class RefLatihanStrukturalResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefLatihanStrukturalResponse]
