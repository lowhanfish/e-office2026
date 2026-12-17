from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime



class CreateBiodata(BaseModel):
    pns_id : str
    nipBaru : str
    nipLama : Optional[str] = None
    nama : str
    tempatLahirId : str
    tglLahir : date
    agamaId : str
    jenisKelamin : str
    nik :str
    jenisIdDokumenId : str
    nomorIdDocument : str
    statusHidup : str

class ReadBiodata(CreateBiodata):
    created_at : datetime
    created_by : str

class ReadBiodataList(BaseModel):
    skip : int = 0
    limit : int = 100
    total : int 
    data : List[ReadBiodata]
