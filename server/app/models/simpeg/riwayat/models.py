from sqlalchemy import Column, Integer, String, CHAR, Boolean, Text, DateTime, Date, ForeignKey, Enum, SmallInteger, func
from sqlalchemy.orm import relationship
import uuid
import enum

from app.db.session import Base


class Biodata(Base):
    __tablename__ = "biodata"
    id = Column(String(50), primary_key=True, index=True, nullable=False, default=lambda:str(uuid.uuid4()))
    pns_id = Column(String(50), index=True, unique=True, nullable=False)
    nipBaru = Column(String(35), index=True, unique=True, nullable=False)
    nipLama = Column(String(35), index=True, unique=True, nullable=True)
    nama = Column(String(100), nullable=False)
    tempatLahirId = Column(String(50), nullable=False, comment="kolom kode table ref_jns_lokasi")
    tglLahir = Column(Date, nullable=False)
    agamaId = Column(CHAR(2), nullable=False)
    jenisKelamin = Column(CHAR(1), index=True, nullable=False, default="M", comment="M=Male, F=Female")
    nik = Column(String(50), unique=True, nullable=False)
    jenisIdDokumenId = Column(CHAR(1), nullable=False, comment="kolom kode table jenis_id_dokumen")
    nomorIdDocument = Column(String(50), unique=True, nullable=False)
    statusHidup = Column(CHAR(2), nullable=False, comment="kolom kode table ref_status_hidup")
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

# class Riwayat(Base):
#     __tablename__ = "riwayat_jabatan"
#     id = Column(String(50), primary_key=True, index=True, nullable=False, default=lambda:str(uuid.uuid4()))
#     pns_id = Column()
#     instansiId = Column()
#     instansiIndukId = Column()
#     satuanKerjaId = Column()
#     unorId = Column()
#     eselonId = Column()
#     jenisJabatan = Column()
#     jabatanFungsionalId = Column()
#     jabatanFungsionalUmumId = Column()
#     nomorSk = Column()
#     tanggalSk = Column()
#     tmtJabatan = Column()
#     tmtPelantikan = Column()

