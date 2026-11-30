from app.schemas.simpeg.master.base_schema import MasterCreate, MasterResponse
from pydantic import BaseModel, ConfigDict, field_validator
from datetime import datetime
from typing import List, Optional

class RefUnorResponse(BaseModel):
    id : str
    nama : str
    parent_id : Optional[str]
    parent_id_nama : Optional[str] | None = None
    sub_unit_kerja : Optional[str] | None = None
    sub_unit_kerja_nama : Optional[str] | None = None
    created_by : Optional[str]
    created_at : Optional[datetime]
    model_config = ConfigDict(from_attributes=True)

class RefUnorCreate(BaseModel):
    nama : str
    parent_id : Optional[str] | None = None
    sub_unit_kerja : Optional[str] = None

    # pilihan kosong disimpan sebagai null karena kolom ini foreign key
    @field_validator("parent_id", "sub_unit_kerja", mode="before")
    @classmethod
    def kosong_jadi_null(cls, value):
        return value or None

class RefUnorResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefUnorResponse]