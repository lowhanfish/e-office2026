from app.schemas.simpeg.master.base_schema import MasterCreate, MasterResponse
from pydantic import BaseModel, Field
from typing import List, Optional


class RefSubJabatanResponse(MasterResponse):
    ref_kel_jabatan_id : str
    ref_kel_jabatan_nama : Optional[str] = None
    ref_jns_jabatan_nama : Optional[str] = None
    ref_rumpun_jabatan_nama : Optional[str] = None
    status : bool


class RefSubJabatanCreate(MasterCreate):
    kode : str = Field(min_length=1, max_length=50)
    nama : str = Field(min_length=1, max_length=150)
    ref_kel_jabatan_id : str = Field(min_length=1, max_length=50)
    status : bool = True


class RefSubJabatanResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefSubJabatanResponse]
