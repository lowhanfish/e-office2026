from app.schemas.simpeg.master.base_schema import MasterCreate, MasterResponse
from pydantic import BaseModel, Field
from typing import List


class RefJnsPemberhentianResponse(MasterResponse):
    pass


class RefJnsPemberhentianCreate(MasterCreate):
    # Panjang maksimal mengikuti kolom di tabel ref_jns_pemberhentian
    kode : str = Field(min_length=1, max_length=2)
    nama : str = Field(min_length=1, max_length=100)


class RefJnsPemberhentianResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefJnsPemberhentianResponse]
