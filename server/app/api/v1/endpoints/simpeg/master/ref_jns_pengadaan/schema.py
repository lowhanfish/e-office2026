from app.schemas.simpeg.master.base_schema import MasterCreate, MasterResponse
from pydantic import BaseModel, Field
from typing import List


class RefJnsPengadaanResponse(MasterResponse):
    pass


class RefJnsPengadaanCreate(MasterCreate):
    # Panjang maksimal mengikuti kolom di tabel ref_jns_pengadaan
    kode : str = Field(min_length=1, max_length=2)
    nama : str = Field(min_length=1, max_length=150)


class RefJnsPengadaanResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefJnsPengadaanResponse]
