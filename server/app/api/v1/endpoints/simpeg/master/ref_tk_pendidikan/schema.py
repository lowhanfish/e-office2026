from pydantic import BaseModel
from typing import List
from app.schemas.simpeg.master.base_schema import MasterBase, MasterCreate, MasterResponse
from typing import Optional

class RefTKPendidikanResponse(MasterResponse):
    group_tk_pend_nm : str
    keterangan : Optional[str] = None

class RefTKPendidikanCreate(MasterCreate):
    group_tk_pend_nm : str
    keterangan : str

class RefTKPendidikanUpdate(MasterBase):
    kode : Optional[str] = None
    nama : Optional[str] = None
    group_tk_pend_nm : Optional[str] = None
    keterangan : Optional[str] = None

class RefTKPendidikanResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefTKPendidikanResponse]
