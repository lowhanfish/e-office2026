from app.schemas.simpeg.master.base_schema import MasterCreate, MasterResponse
from pydantic import BaseModel, Field
from typing import List, Literal, Optional


class RefLokasiResponse(MasterResponse):
    kanreg_id : Optional[str] = None
    ref_lokasi_id : Optional[str] = None
    ref_lokasi_nama : Optional[str] = None
    kode_cepat : Optional[str] = None
    ref_jns_lokasi_id : str
    ref_jns_lokasi_nama : Optional[str] = None
    jenis_kabupaten : Optional[str] = None

class RefLokasiResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefLokasiResponse]

class RefLokasiCreate(MasterCreate):
    kode : str = Field(min_length=1, max_length=50)
    nama : str = Field(min_length=1, max_length=100)
    kanreg_id : Optional[str] = Field(default=None, max_length=100)
    # kode lokasi induk
    ref_lokasi_id : Optional[str] = Field(default=None, max_length=100)
    kode_cepat : Optional[str] = Field(default=None, max_length=10)
    ref_jns_lokasi_id : str
    # KOT = kota, KBP = kabupaten
    jenis_kabupaten : Optional[Literal["KOT", "KBP"]] = None

class RefLokasiUpdate(BaseModel):
    kode : Optional[str] = Field(default=None, min_length=1, max_length=50)
    nama : Optional[str] = Field(default=None, min_length=1, max_length=100)
    kanreg_id : Optional[str] = Field(default=None, max_length=100)
    ref_lokasi_id : Optional[str] = Field(default=None, max_length=100)
    kode_cepat : Optional[str] = Field(default=None, max_length=10)
    ref_jns_lokasi_id : Optional[str] = None
    jenis_kabupaten : Optional[Literal["KOT", "KBP"]] = None
