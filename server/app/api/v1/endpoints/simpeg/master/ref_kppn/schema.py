from pydantic import BaseModel
from typing import List
from app.schemas.simpeg.master.base_schema import MasterCreate, MasterResponse, MasterUpdate

class RefKPPNResponse(MasterResponse):
    pass

class RefKPPNCreate(MasterCreate):
    pass

class RefKPPNUpdate(MasterResponse):
    pass

class RefKPPNResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefKPPNResponse]
