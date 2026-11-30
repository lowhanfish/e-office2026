from app.schemas.simpeg.master.base_schema import MasterCreate, MasterResponse
from pydantic import BaseModel, Field
from typing import List


class RefJnsPensiunResponse(MasterResponse):
    pass


class RefJnsPensiunCreate(MasterCreate):
    # Panjang maksimal mengikuti kolom di tabel ref_jns_pensiun
    kode : str = Field(min_length=1, max_length=2)
    nama : str = Field(min_length=1, max_length=50)


class RefJnsPensiunResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefJnsPensiunResponse]
