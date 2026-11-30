from app.schemas.simpeg.master.base_schema import MasterCreate, MasterResponse
from pydantic import BaseModel, Field
from typing import List


class RefJnsKpResponse(MasterResponse):
    pass


class RefJnsKpCreate(MasterCreate):
    # Panjang maksimal mengikuti kolom di tabel ref_jns_kp
    kode : str = Field(min_length=1, max_length=3)
    nama : str = Field(min_length=1, max_length=60)


class RefJnsKpResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefJnsKpResponse]
