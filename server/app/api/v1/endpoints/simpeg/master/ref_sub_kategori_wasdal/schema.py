from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import List, Optional


class RefSubKategoriWasdalResponse(BaseModel):
    id : str
    kode : str
    nama : str
    ref_kategori_detail_wasdal_id : str
    ref_kategori_detail_wasdal_nama : Optional[str] = None
    ref_kategori_wasdal_nama : Optional[str] = None
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefSubKategoriWasdalCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=5)
    nama : str = Field(min_length=1, max_length=150)
    ref_kategori_detail_wasdal_id : str = Field(min_length=1, max_length=5)


class RefSubKategoriWasdalResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefSubKategoriWasdalResponse]
