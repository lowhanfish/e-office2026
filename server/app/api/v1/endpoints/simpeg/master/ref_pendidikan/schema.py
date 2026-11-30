from app.schemas.simpeg.master.base_schema import MasterCreate, MasterResponse, MasterUpdate
from pydantic import BaseModel
from typing import List, Optional

class RefPendidikanResponse(MasterResponse):
    ref_tk_pendidikan_id : str
    ref_tk_pendidikan_nama : Optional[str] = None
    group_tk_pend_nm : Optional[str] = None
    status : bool

class RefPendidikanCreate(MasterCreate):
    ref_tk_pendidikan_id : str
    status : bool = True

class RefPendidikanUpdate(MasterUpdate):
    ref_tk_pendidikan_id : Optional[str] = None
    status : Optional[bool] = None

class RefPendidikanResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefPendidikanResponse]
