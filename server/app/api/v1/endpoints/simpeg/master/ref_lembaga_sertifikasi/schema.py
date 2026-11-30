from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import List, Optional


class RefLembagaSertifikasiResponse(BaseModel):
    id : str
    kode : str
    nama : str
    status : bool
    created_by : Optional[str] = None
    created_at : Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class RefLembagaSertifikasiCreate(BaseModel):
    kode : str = Field(min_length=1, max_length=10)
    nama : str = Field(min_length=1, max_length=150)
    status : bool = True


class RefLembagaSertifikasiResponseList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int
    data : List[RefLembagaSertifikasiResponse]
