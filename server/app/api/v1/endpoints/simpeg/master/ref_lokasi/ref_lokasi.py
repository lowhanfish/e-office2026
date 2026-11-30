from app.db.transaction import commit_or_raise_unique_conflict
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func, or_
from sqlalchemy.orm import aliased
from typing import List

from app.db.session import get_db
from app.api.deps import get_current_user
from app.models.simpeg.master.models import RefLokasi, RefJnsLokasi
from .schema import RefLokasiCreate, RefLokasiResponse, RefLokasiUpdate, RefLokasiResponseList

router = APIRouter()


def base_query(search : str | None):
    induk = aliased(RefLokasi)
    query = select(
        *RefLokasi.__table__.c,
        induk.nama.label("ref_lokasi_nama"),
        RefJnsLokasi.nama.label("ref_jns_lokasi_nama")
    )
    query = query.outerjoin(induk, induk.kode == RefLokasi.ref_lokasi_id)
    query = query.outerjoin(RefJnsLokasi, RefJnsLokasi.kode == RefLokasi.ref_jns_lokasi_id)

    if search:
        query = query.where(or_(
            RefLokasi.nama.ilike(f"%{search}%"),
            RefLokasi.kode.ilike(f"%{search}%"),
            RefLokasi.kode_cepat.ilike(f"{search}%"),
        ))

    return query


async def check_rujukan(db : AsyncSession, kode : str | None, induk : str | None, jenis : str | None):
    # kosong ("") disamakan dengan tanpa induk
    if induk:
        if induk == kode:
            raise HTTPException(status_code=422, detail="Lokasi tidak boleh menjadi induk dirinya sendiri..!")
        result = await db.execute(select(RefLokasi.id).where(RefLokasi.kode == induk))
        if result.first() is None:
            raise HTTPException(status_code=422, detail="Induk lokasi tidak ditemukan..!")
    if jenis is not None:
        result = await db.execute(select(RefJnsLokasi.id).where(RefJnsLokasi.kode == jenis))
        if result.first() is None:
            raise HTTPException(status_code=422, detail="Jenis lokasi tidak ditemukan..!")


@router.get("/option", response_model=List[RefLokasiResponse])
async def option_ref_lokasi(
    skip : int = 0,
    limit : int = 20,
    search : str | None = None,
    db:AsyncSession = Depends(get_db)
):
    """
    ## Pilihan Ref Lokasi (untuk autocomplete)
    """
    query = base_query(search).order_by(RefLokasi.nama).offset(skip).limit(limit)
    result = await db.execute(query)
    return result.mappings().all()


@router.get("/read", response_model=RefLokasiResponseList)
async def read_ref_lokasi(
    skip : int = 0,
    limit : int = 100,
    search : str | None = None,
    db:AsyncSession = Depends(get_db)
):
    """
    ## Mengambil List Ref Lokasi (per halaman)

    **Parameter:**
    - `skip`   : Int, jumlah data yang dilewati.
    - `limit`  : Int, jumlah data yang ditarik.
    - `search` : String, mencari berdasarkan nama, kode, atau awalan kode cepat.

    **Error yang mungkin terjadi:**
    - `422`: Jika format input tidak sesuai skema.
    """
    query = base_query(search)

    total_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(total_query)
    total = total_result.scalar_one()

    query = query.order_by(RefLokasi.created_at, RefLokasi.kode).offset(skip).limit(limit)
    result = await db.execute(query)

    return {
        "skip" : skip,
        "limit" : limit,
        "total" : total,
        "data" : result.mappings().all(),
    }


@router.post("/create", response_model=RefLokasiResponse)
async def create_ref_lokasi(payload: RefLokasiCreate, db: AsyncSession = Depends(get_db), current_user = Depends(get_current_user)):
    """
    ## Membuat Ref Lokasi
    Menambahkan data Ref Lokasi baru ke dalam sistem.

    **Parameter:**
    - `kode`: **String**, harus unik (sebaiknya di ambil dari `id` tabel referensi BKN).
    - `nama`: **String**, Nama Ref Lokasi.
    - `kanreg_id`: **String**, Id dari kanreg (Lihat di tabel referensi BKN).
    - `ref_lokasi_id`: **String**, Merujuk ke id data lain pada tabel ref_lokasi ini sendiri (Pola Child-Parent).
    - `kode_cepat`: **String**, Kode Cepat dari Ref Lokasi (sebaiknya di ambil dari `kode_cepat` tabel referensi BKN).
    - `ref_jns_lokasi_id`: **String**, Merujuk ke id dari tabel ref_jns_lokasi.

    **Error yang mungkin terjadi:**
    - `422`: Jika format input tidak sesuai skema.
    """
    await check_rujukan(db, payload.kode, payload.ref_lokasi_id, payload.ref_jns_lokasi_id)

    new_data = RefLokasi(
        kode = payload.kode,
        nama = payload.nama,
        kanreg_id = payload.kanreg_id,
        ref_lokasi_id = payload.ref_lokasi_id or None,
        kode_cepat = payload.kode_cepat,
        ref_jns_lokasi_id = payload.ref_jns_lokasi_id,
        jenis_kabupaten = payload.jenis_kabupaten,
        created_by = current_user.id
    )

    db.add(new_data)
    await commit_or_raise_unique_conflict(db)
    await db.refresh(new_data)
    return new_data

@router.put("/update/{id}", response_model=RefLokasiResponse)
async def update_ref_lokasi(id:str, payload: RefLokasiUpdate, db:AsyncSession = Depends(get_db)):
    """
    ## Mengubah Ref Lokasi
    Mengubah data item Ref Lokasi di dalam sistem.

    **Key Path:**
    - `id`: **String**, Di ambil dari `id` data item yang akan kita ubah.

    **Parameter:**
    *(Parameter dapat dihapus jika tidak diperlukan)*
    - `kode`: **String**, harus unik (sebaiknya di ambil dari `id` tabel referensi BKN).
    - `nama`: **String**, Nama Ref Lokasi.
    - `kanreg_id`: **String**, Id dari kanreg (Lihat di tabel referensi BKN).
    - `ref_lokasi_id`: **String**, Merujuk ke id data lain pada tabel ref_lokasi ini sendiri (Pola Child-Parent).
    - `kode_cepat`: **String**, Kode Cepat dari Ref Lokasi (sebaiknya di ambil dari `kode_cepat` tabel referensi BKN).
    - `ref_jns_lokasi_id`: **String**, Merujuk ke id dari tabel ref_jns_lokasi.
   
    **Error yang mungkin terjadi:**
    - `422`: Jika format input tidak sesuai skema.
    - `404`: Jika Id dari data yang akan diupdate tidak ditemukan.
    """
    query = select(RefLokasi).where(RefLokasi.id == id)
    result = await db.execute(query)
    db_data = result.scalar_one_or_none()

    if not db_data:
        raise HTTPException(status_code=404, detail="id dari data yang anda tuju tidak ditemukan")
    
    update_data = payload.model_dump(exclude_unset=True)
    if "ref_lokasi_id" in update_data:
        update_data["ref_lokasi_id"] = update_data["ref_lokasi_id"] or None
    await check_rujukan(db, update_data.get("kode", db_data.kode), update_data.get("ref_lokasi_id"), update_data.get("ref_jns_lokasi_id"))
    for key, value in update_data.items():
        if hasattr(db_data, key):
            setattr(db_data, key, value)

    await commit_or_raise_unique_conflict(db)
    await db.refresh(db_data)
    return db_data


@router.delete("/delete/{id}")
async def delete_ref_lokasi(id:str, db:AsyncSession = Depends(get_db)):
    """
    ## Menghapus Ref Lokasi
    Menghapus data item Ref Lokasi di dalam sistem.

    **Key Path:**
    - `id`: **String**, Di ambil dari `id` data item yang akan kita ubah.

    **Error yang mungkin terjadi:**
    - `422`: Jika format input tidak sesuai skema.x
    - `404`: Jika Id dari data yang akan dihapus tidak ditemukan.
    """
    query = select(RefLokasi).where(RefLokasi.id == id)
    result = await db.execute(query)
    db_data = result.scalar_one_or_none()

    if not db_data:
        raise HTTPException(status_code=404, detail="id dari data yang anda tuju tidak ditemukan")
    
    nama = db_data.nama
    await db.delete(db_data)
    await commit_or_raise_unique_conflict(db)
    return {
        "message" : f"Referensi Lokasi : '{nama}', telah dihapus"
    }
