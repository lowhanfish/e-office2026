from app.schemas.simpeg.master.base_schema import MasterCreate, MasterResponse
from pydantic import BaseModel, Field
from typing import List, Literal, Optional


class HukdisResponse(MasterResponse):
    jenis_tingkat_hukuman_id : Optional[str] = None


class HukdisCreate(MasterCreate):
    kode : str = Field(min_length=1, max_length=50)
    nama : str = Field(min_length=1, max_length=100)
    # R = ringan, S = sedang, B = berat
    jenis_tingkat_hukuman_id : Optional[Literal["R", "S", "B"]] = None


class HukdisResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[HukdisResponse]
