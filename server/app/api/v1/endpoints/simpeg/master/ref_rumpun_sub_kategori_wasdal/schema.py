from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import List, Optional


class RefRumpunSubKategoriWasdalResponse(BaseModel):
    id : str
    kode : str
    nama : str
    ref_sub_kategori_wasdal_id : str
    ref_sub_kategori_wasdal_nama : Optional[str] = None
    ref_kategori_detail_wasdal_nama : Optional[str] = None
    ref_kategori_wasdal_nama : Optional[str] = None
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefRumpunSubKategoriWasdalCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=5)
    nama : str = Field(min_length=1, max_length=150)
    ref_sub_kategori_wasdal_id : str = Field(min_length=1, max_length=5)


class RefRumpunSubKategoriWasdalResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefRumpunSubKategoriWasdalResponse]
