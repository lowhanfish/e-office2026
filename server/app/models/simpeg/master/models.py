from sqlalchemy import Column, Integer, Boolean, String, Boolean, Text, DateTime, CHAR, ForeignKey, Enum, SmallInteger, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
import uuid

from app.db.session import Base

class StatusJabfung(enum.Enum):
    N = "Jabatan yang masih berlaku"
    O = "Jabatan yang tidak berlaku"
    X = "Jabatan yang terus berlaku"

class User(Base):
    __tablename__ = "sys_user"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    username = Column(String(50), nullable=False, unique=True, index=True)
    email = Column(String(100), nullable=False, unique=True)
    
    # KUNCI KEAMANAN: Kita simpan password yang sudah di-hash di sini
    hashed_password = Column(String(255), nullable=False)
    
    nama_lengkap = Column(String(100), nullable=True)
    nip = Column(String(20), nullable=True, unique=True) # Khusus ASN/Pegawai
    
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())

class RefStatusPegawai(Base):
    __tablename__ = "ref_status_pegawai"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class RefJnsPegawai(Base):
    __tablename__ = "ref_jns_pegawai"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class RefJnsKawin(Base):
    __tablename__ = "ref_jns_kawin"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class RefStatusHidup(Base):
    __tablename__ = "ref_status_hidup"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Agama(Base):
    __tablename__ = "ref_agama"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # bidata_rel = relationship("Biodata", back_populates="ref_agama_rel")


class RefAsnJenisJabatan(Base):
    __tablename__ = "ref_asn_jenis_jabatan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relationship
    ref_jenjang_jabatan_rel = relationship("RefJenjangJabatan", back_populates="ref_asn_jenis_jabatan_rel", passive_deletes="all")


class RefLevelKompetensiAsn(Base):
    __tablename__ = "ref_level_kompetensi_asn"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relationship
    ref_jenjang_jabatan_rel = relationship("RefJenjangJabatan", back_populates="ref_level_kompetensi_asn_rel", passive_deletes="all")


class Esselon(Base):
    __tablename__ = "ref_esselon"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(CHAR(2), index=True, nullable=False, unique=True)
    nama = Column(String(10), nullable=False)
    jabatan_asn = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    ref_jabatan_struktural_rel = relationship("RefJabatanStruktural", back_populates="ref_esselon_rel")

class RumpunJabatan(Base):
    __tablename__ = "ref_rumpun_jabatan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    kode_cepat = Column(CHAR(3), index=True, nullable=True)
    nama = Column(String(250), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    # Relationship
    # ref_kel_jabatan = relationship("KelJabatan", back_populates="ref_rumpun_jabatan_rel")

class SubUnitKerja(Base):
    __tablename__ = "ref_sub_unit_kerja"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    unit_induk = Column(Boolean(), index=True, default=False)
    nama = Column(Text(), nullable=False)
    penyedia_pbj = Column(Boolean(), default=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relationship
    ref_unor_rel = relationship("Unor", back_populates="ref_sub_unit_kerja_rel", passive_deletes="all")


class Unor(Base):
    __tablename__ = "ref_unor"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    nama = Column(String(255), nullable=False)
    parent_id = Column(String(50), ForeignKey("ref_unor.id"), index=True, nullable=True, default=None)
    sub_unit_kerja = Column(String(50), ForeignKey("ref_sub_unit_kerja.id", name="fk_unor_sub_unit_kerja"), index=True, default=None, comment="dari kolom id tabel ref_sub_unit_kerja")
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    ref_jabatan_struktural_rel = relationship("RefJabatanStruktural", back_populates="ref_unor_rel")

    parent = relationship(
        "Unor",
        remote_side=[id],
        back_populates="children"
    )

    children = relationship(
        "Unor",
        back_populates="parent"
    )
    ref_sub_unit_kerja_rel = relationship("SubUnitKerja", back_populates="ref_unor_rel")


class RumpunJabatanJF(Base):
    __tablename__ = "ref_rumpun_jabatan_jf"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    kode_rumpun = Column(CHAR(3), index=True, nullable=True, comment="di ambil dari kode_cepat tabel ref_rumpun_jabatan")
    nama = Column(String(250), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class JenisJabatan(Base):
    __tablename__ = "ref_jns_jabatan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(CHAR(2), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationship
    ref_kel_jabatan_rel = relationship("KelJabatan", back_populates="ref_jns_jabatan_rel")



class RefJnsJabatanUmum(Base):
    __tablename__ = "ref_jns_jabatan_umum"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class KelJabatan(Base):
    __tablename__ = "ref_kel_jabatan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(CHAR(50), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    ref_jns_jabatan_id = Column(String(2), ForeignKey("ref_jns_jabatan.kode"),index=True, nullable=False, comment="dari kolom kode tabel ref_jns_jabatan")
    ref_rumpun_jabatan_id = Column(String(50), ForeignKey("ref_rumpun_jabatan_jf.kode"),index=True, nullable=True, comment="dari kolom kode tabel ref_rumpun_jabatan_jf")
    pembina_id = Column(String(50), ForeignKey("ref_instansi.kode"), index=True, nullable=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationship
    ref_jns_jabatan_rel = relationship("JenisJabatan", back_populates="ref_kel_jabatan_rel")
    ref_instansi_rel = relationship("Instansi", back_populates="ref_kel_jabatan_rel")

    ref_jabatan_fungsional = relationship("RefJabatanFungsional", back_populates="ref_kel_jabatan_rel")
    ref_sub_jabatan_rel = relationship("RefSubJabatan", back_populates="ref_kel_jabatan_rel", passive_deletes="all")


class RefSubJabatan(Base):
    __tablename__ = "ref_sub_jabatan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    ref_kel_jabatan_id = Column(CHAR(50), ForeignKey("ref_kel_jabatan.kode"), index=True, nullable=False, comment="dari kolom kode tabel ref_kel_jabatan")
    nama = Column(String(150), nullable=False)
    status = Column(Boolean, nullable=False, default=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relationship
    ref_kel_jabatan_rel = relationship("KelJabatan", back_populates="ref_sub_jabatan_rel")


class RefHukdis(Base):
    __tablename__ = "ref_hukdis"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    jenis_tingkat_hukuman_id = Column(CHAR(1), nullable=True, comment="R = ringan, S = sedang, B = berat")
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
class RefRiwayat(Base):
    __tablename__ = "ref_riwayat"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefPenugasan(Base):
    __tablename__ = "ref_jns_penugasan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(CHAR(5), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class RefJnsKp(Base):
    __tablename__ = "ref_jns_kp"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(3), index=True, nullable=False, unique=True)
    nama = Column(String(60), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJnsPengadaan(Base):
    __tablename__ = "ref_jns_pengadaan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(150), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJnsPensiun(Base):
    __tablename__ = "ref_jns_pensiun"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJnsPemberhentian(Base):
    __tablename__ = "ref_jns_pemberhentian"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJenjangJabatanFungsional(Base): #jenjang untuk fungsional bukan struktural
    __tablename__ = "ref_jenjang_jabatan_fungsional"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(CHAR(5), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    ref_jabatan_fungsional = relationship("RefJabatanFungsional", back_populates="ref_jenjang_jabatan_fungsional_rel")


# jabatan_fungsional_id
    ref_koefisien_rel = relationship("RefKoefisien", back_populates="ref_jenjang_jabatan_fungsional_rel", passive_deletes="all")


class RefJabatanFungsional(Base):
    __tablename__ = "ref_jabatan_fungsional"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    kode_cepat = Column(String(6), index=True, nullable=False, unique=True)
    nama = Column(String(250), nullable=False)
    bup_usia = Column(SmallInteger, nullable=False)
    ref_kel_jabatan_id = Column(String(50), ForeignKey("ref_kel_jabatan.kode"), index=True, nullable=False, comment="dari kolom kode tabel ref_kel_jabatan")
    jenjang = Column(String(50), ForeignKey("ref_jenjang_jabatan_fungsional.kode"), index=True, nullable=False, comment="Kode dari tabel ref_jenjang_jabatan_fungsional")
    status = Column(Enum(StatusJabfung), nullable=False, index=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    # relationship
    ref_kel_jabatan_rel = relationship("KelJabatan", back_populates="ref_jabatan_fungsional")
    ref_jenjang_jabatan_fungsional_rel = relationship("RefJenjangJabatanFungsional", back_populates="ref_jabatan_fungsional")


class RefJabatanFungsionalUmum(Base):
    __tablename__ = "ref_jabatan_fungsional_umum"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), unique=True, nullable=False)
    nama = Column(String(150), nullable=False)
    kode_cepat = Column(String(10),nullable=False)
    status = Column(Boolean, default=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class RefJenjangJabatan(Base): #Fungsional tertentu dan Struktural
    __tablename__ = "ref_jenjang_jabatan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    asn_jenis_jabatan_id = Column(String(2), ForeignKey("ref_asn_jenis_jabatan.kode", name="fk_jenjang_jabatan_asn_jenis"), index=True, nullable=False, comment="dari kolom kode tabel ref_asn_jenis_jabatan")
    level_kompetensi_jabatan = Column(String(2), ForeignKey("ref_level_kompetensi_asn.kode", name="fk_jenjang_jabatan_level_kompetensi"), index=True, nullable=False, comment="dari kolom kode tabel ref_level_kompetensi_asn")
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relationship
    ref_asn_jenis_jabatan_rel = relationship("RefAsnJenisJabatan", back_populates="ref_jenjang_jabatan_rel")
    ref_level_kompetensi_asn_rel = relationship("RefLevelKompetensiAsn", back_populates="ref_jenjang_jabatan_rel")


class RefJabatanStruktural(Base):
    __tablename__ = "ref_jabatan_struktural"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), unique=True, nullable=False)
    nama = Column(String(150), nullable=False)
    kode_cepat = Column(String(10),nullable=False)
    ref_esselon_id = Column(String(50), ForeignKey("ref_esselon.kode"),index=True, nullable=True)
    ref_unor_id = Column(String(50), ForeignKey("ref_unor.id"),index=True, nullable=True)
    status = Column(Boolean, default=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    ref_esselon_rel = relationship("Esselon", back_populates="ref_jabatan_struktural_rel")
    ref_unor_rel = relationship("Unor", back_populates="ref_jabatan_struktural_rel")


class RefGolongan(Base):
    __tablename__ = "ref_golongan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(CHAR(3), index=True, nullable=False) 
    nama = Column(CHAR(5), nullable=False)
    nama_pangkat = Column(String(25), nullable=False)
    gol_pppk = Column(CHAR(5), nullable=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class RefDokumen(Base):
    __tablename__ = "ref_dokumen"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(10), index=True, nullable=False, unique=True)
    document = Column(String(150), nullable=False)
    layanan_nama = Column(String(100), nullable=False)
    file_type = Column(String(5), nullable=True)
    link_proses = Column(String(255), nullable=True)
    mandatory = Column(Boolean, nullable=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class JenisInstansi(Base):
    __tablename__ = "jenis_instansi"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(35), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    ref_instansi_rel = relationship("Instansi", primaryjoin="JenisInstansi.kode == Instansi.jenis",back_populates="jenis_instansi_rel", cascade="all, delete-orphan")

class JenisInstansiId(Base):
    __tablename__ = "jenis_instansi_id"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(8), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    ref_instansi_rel = relationship("Instansi", primaryjoin="JenisInstansiId.kode == Instansi.jenis_instansi_id", back_populates="jenis_instansi_id_rel", cascade="all, delete-orphan")

class Instansi(Base):
    __tablename__ = "ref_instansi"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    kode_cepat = Column(CHAR(5), index=True, nullable=True)
    nama = Column(String(250), nullable=False)
    jenis = Column(String(2), ForeignKey("jenis_instansi.kode", ondelete="CASCADE"), index=True, nullable=False)
    jenis_instansi_id = Column(String(8), ForeignKey("jenis_instansi_id.kode", ondelete="CASCADE"), index=True, nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    ref_kel_jabatan_rel = relationship("KelJabatan", back_populates="ref_instansi_rel")
    jenis_instansi_rel = relationship("JenisInstansi", primaryjoin="Instansi.jenis == JenisInstansi.kode", back_populates="ref_instansi_rel")
    jenis_instansi_id_rel = relationship("JenisInstansiId", primaryjoin="Instansi.jenis_instansi_id == JenisInstansiId.kode", back_populates="ref_instansi_rel")
    ref_satker_rel = relationship("Satker", primaryjoin="Instansi.kode == Satker.instansi_id",back_populates="ref_instansi_rel", cascade="all, delete-orphan")

class Satker(Base):
    __tablename__ = "satker"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4())) 
    kode = Column(String(50), index=True, nullable=False)
    nama = Column(String(250), nullable=False)
    instansi_id = Column(String(50), ForeignKey("ref_instansi.kode", ondelete="CASCADE"), index=True, nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    ref_instansi_rel = relationship("Instansi", primaryjoin="Satker.instansi_id == Instansi.kode",back_populates="ref_satker_rel")

class RefKPPN(Base):
    __tablename__ = "ref_kppn"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class RumpunPendidikan(Base):
    __tablename__ = "ref_rumpun_pendidikan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(3), index=True, nullable=False, unique=True)
    nama = Column(String(150), nullable=False)
    kode_cepat = Column(String(3), index=True, nullable=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefTKPendidikan (Base):
    __tablename__ = "ref_tk_pendidikan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), unique=True, nullable=False)
    nama = Column(String(50), nullable=False)
    group_tk_pend_nm = Column(String(50), nullable=False)
    keterangan = Column(Text, nullable=True, default="-")
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    ref_pendidikan_rel = relationship("RefPendidikan", back_populates="ref_tk_pendidikan_rel")

class RefPendidikan (Base):
    __tablename__ = "ref_pendidikan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), unique=True, nullable=False)
    ref_tk_pendidikan_id = Column(String(50), ForeignKey("ref_tk_pendidikan.kode"), index=True, nullable=False, comment="dari kolom kode tabel ref_tk_pendidikan")
    nama = Column(String(150), nullable=False)
    status = Column(Boolean, default=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    #relationship
    ref_tk_pendidikan_rel = relationship("RefTKPendidikan", back_populates="ref_pendidikan_rel")

class RefJnsLokasi(Base):
    __tablename__ = "ref_jns_lokasi"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    ref_lokasi_rel = relationship("RefLokasi", back_populates="ref_jns_lokasi_rel", cascade="all, delete-orphan")

class RefLokasi(Base):
    __tablename__ = "ref_lokasi"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    kanreg_id = Column(String(100), nullable=True)
    ref_lokasi_id = Column(String(50), ForeignKey("ref_lokasi.kode", name="fk_lokasi_induk"), index=True, nullable=True, comment="kode lokasi induk dari tabel ini sendiri (Children-parents)")
    kode_cepat = Column(String(10), index=True, nullable=True)
    jenis_kabupaten = Column(String(5), nullable=True, comment="KOT = kota, KBP = kabupaten")
    ref_jns_lokasi_id = Column(String(50), ForeignKey("ref_jns_lokasi.kode", ondelete="CASCADE"), index=True, nullable=False, comment="dari kolom kode tabel ref_jns_lokasi")
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    ref_jns_lokasi_rel = relationship("RefJnsLokasi", back_populates="ref_lokasi_rel")
    induk = relationship("RefLokasi", remote_side="RefLokasi.kode", back_populates="anak")
    anak = relationship("RefLokasi", back_populates="induk", passive_deletes="all")


class RefKPKN(Base):
    __tablename__ = "ref_kpkn"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class JenisIdDokumen(Base):
    __tablename__ = "jenis_id_dokumen"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class RefKedudukanHukum(Base):
    __tablename__ = "ref_kedudukan_hukum"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class RefTaspenId(Base):
    __tablename__ = "ref_taspen_id"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(CHAR(3), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    ktua_id = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class RefJnsMutasi(Base):
    __tablename__ = "ref_jns_mutasi"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(CHAR(2), index=True, nullable=False, unique=True)
    nama = Column(String(25), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefAlasanHukdis(Base):
    __tablename__ = "ref_alasan_hukdis"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(32), index=True, nullable=False, unique=True)
    nama = Column(String(500), nullable=False)
    keterangan = Column(String(20), nullable=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefCltn(Base):
    __tablename__ = "ref_cltn"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefKelPenghargaan(Base):
    __tablename__ = "ref_kel_penghargaan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(3), index=True, nullable=False, unique=True)
    nama = Column(String(150), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJnsPenghargaan(Base):
    __tablename__ = "ref_jns_penghargaan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(3), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefSkalaPenghargaan(Base):
    __tablename__ = "ref_skala_penghargaan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefLatihanStruktural(Base):
    __tablename__ = "ref_latihan_struktural"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    eselon_level = Column(String(2), nullable=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJnsDiklat(Base):
    __tablename__ = "ref_jns_diklat"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(3), index=True, nullable=False, unique=True)
    nama = Column(String(150), nullable=False)
    jenis_kursus_sertipikat = Column(String(1), nullable=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJnsKursus(Base):
    __tablename__ = "ref_jns_kursus"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(32), index=True, nullable=False, unique=True)
    nama = Column(String(150), nullable=False)
    kode_cepat = Column(String(10), nullable=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJnsSertifikasi(Base):
    __tablename__ = "ref_jns_sertifikasi"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefLembagaSertifikasi(Base):
    __tablename__ = "ref_lembaga_sertifikasi"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(10), index=True, nullable=False, unique=True)
    nama = Column(String(150), nullable=False)
    status = Column(Boolean, nullable=False, default=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefRumpunSertifikasi(Base):
    __tablename__ = "ref_rumpun_sertifikasi"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(3), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJnsKompetensi(Base):
    __tablename__ = "ref_jns_kompetensi"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(3), index=True, nullable=False, unique=True)
    nama = Column(String(150), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefTujuanPenkom(Base):
    __tablename__ = "ref_tujuan_penkom"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefMetodePenkom(Base):
    __tablename__ = "ref_metode_penkom"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    peraturan = Column(String(100), nullable=True)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefKuadranNilai(Base):
    __tablename__ = "ref_kuadran_nilai"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefPerilakuKinerja(Base):
    __tablename__ = "ref_perilaku_kinerja"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefKoefisien(Base):
    __tablename__ = "ref_koefisien"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(3), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    kriteria = Column(Float, nullable=False)
    persentase = Column(Float, nullable=False)
    keterangan = Column(String(50), nullable=True)
    jenjang = Column(CHAR(5), ForeignKey("ref_jenjang_jabatan_fungsional.kode", name="fk_koefisien_jenjang"), index=True, nullable=True, comment="Kode dari tabel ref_jenjang_jabatan_fungsional")
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relationship
    ref_jenjang_jabatan_fungsional_rel = relationship("RefJenjangJabatanFungsional", back_populates="ref_koefisien_rel")


class RefPeriodik(Base):
    __tablename__ = "ref_periodik"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJnsAnak(Base):
    __tablename__ = "ref_jns_anak"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJnsDokumenKeluarga(Base):
    __tablename__ = "ref_jns_dokumen_keluarga"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(50), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefProfesi(Base):
    __tablename__ = "ref_profesi"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(32), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefJnsKepanitiaan(Base):
    __tablename__ = "ref_jns_kepanitiaan"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(2), index=True, nullable=False, unique=True)
    nama = Column(String(200), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefPeraturanHukdis(Base):
    __tablename__ = "ref_peraturan_hukdis"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(50), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class RefKategoriWasdal(Base):
    __tablename__ = "ref_kategori_wasdal"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(36), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relationship
    ref_kategori_detail_wasdal_rel = relationship("RefKategoriDetailWasdal", back_populates="ref_kategori_wasdal_rel", passive_deletes="all")


class RefKategoriDetailWasdal(Base):
    __tablename__ = "ref_kategori_detail_wasdal"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(5), index=True, nullable=False, unique=True)
    nama = Column(String(100), nullable=False)
    ref_kategori_wasdal_id = Column(String(36), ForeignKey("ref_kategori_wasdal.kode"), index=True, nullable=False, comment="dari kolom kode tabel ref_kategori_wasdal")
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relationship
    ref_kategori_wasdal_rel = relationship("RefKategoriWasdal", back_populates="ref_kategori_detail_wasdal_rel")
    ref_sub_kategori_wasdal_rel = relationship("RefSubKategoriWasdal", back_populates="ref_kategori_detail_wasdal_rel", passive_deletes="all")


class RefSubKategoriWasdal(Base):
    __tablename__ = "ref_sub_kategori_wasdal"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(5), index=True, nullable=False, unique=True)
    nama = Column(String(150), nullable=False)
    ref_kategori_detail_wasdal_id = Column(String(5), ForeignKey("ref_kategori_detail_wasdal.kode"), index=True, nullable=False, comment="dari kolom kode tabel ref_kategori_detail_wasdal")
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relationship
    ref_kategori_detail_wasdal_rel = relationship("RefKategoriDetailWasdal", back_populates="ref_sub_kategori_wasdal_rel")
    ref_rumpun_sub_kategori_wasdal_rel = relationship("RefRumpunSubKategoriWasdal", back_populates="ref_sub_kategori_wasdal_rel", passive_deletes="all")


class RefRumpunSubKategoriWasdal(Base):
    __tablename__ = "ref_rumpun_sub_kategori_wasdal"
    id = Column(String(50), primary_key=True, index=True, default=lambda:str(uuid.uuid4()))
    kode = Column(String(5), index=True, nullable=False, unique=True)
    nama = Column(String(150), nullable=False)
    ref_sub_kategori_wasdal_id = Column(String(5), ForeignKey("ref_sub_kategori_wasdal.kode"), index=True, nullable=False, comment="dari kolom kode tabel ref_sub_kategori_wasdal")
    created_by = Column(String(50), index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # relationship
    ref_sub_kategori_wasdal_rel = relationship("RefSubKategoriWasdal", back_populates="ref_rumpun_sub_kategori_wasdal_rel")
