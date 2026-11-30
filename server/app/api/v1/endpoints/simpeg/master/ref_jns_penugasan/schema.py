from app.schemas.simpeg.master.base_schema import MasterCreate, MasterResponse
from pydantic import BaseModel, Field
from typing import List


class RefPenugasanResponse(MasterResponse):
    pass


class RefPenugasanCreate(MasterCreate):
    # Panjang maksimal mengikuti kolom di tabel ref_jns_penugasan
    kode : str = Field(min_length=1, max_length=5)
    nama : str = Field(min_length=1, max_length=50)


class RefPenugasanResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefPenugasanResponse]
