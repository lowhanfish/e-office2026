from app.db.transaction import commit_or_raise_unique_conflict
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import func
from typing import List

from app.db.session import get_db
from app.api.deps import get_current_user
from .schema import RefKPPNCreate, RefKPPNResponse, RefKPPNUpdate, RefKPPNResponseList
from app.models.simpeg.master.models import RefKPPN

router = APIRouter()

@router.get("/read", response_model=RefKPPNResponseList)
async def read(
    skip : int = 0,
    limit : int = 100,
    search : str | None = None,
    db : AsyncSession = Depends(get_db)
):
    query = select(RefKPPN)
    if search:
        query = query.where(RefKPPN.nama.ilike(f"%{search}%"))

    total_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(total_query)
    total = total_result.scalar_one()

    query = query.order_by(RefKPPN.created_at, RefKPPN.kode).offset(skip).limit(limit)
    result = await db.execute(query)

    return {
        "skip" : skip,
        "limit" : limit,
        "total" : total,
        "data" : result.scalars().all(),
    }


@router.post("/create", response_model=RefKPPNResponse)
async def create_ref_kppn(payload: RefKPPNCreate, db: AsyncSession = Depends(get_db), current_user = Depends(get_current_user)):
    """
    ## Membuat Ref KPPN
    Menambahkan data Ref KPPN baru ke dalam sistem.

    **Parameter:**
    - `kode`: **String**, harus unik (sebaiknya di ambil dari `id` tabel referensi BKN).
    - `nama`: **String**, Nama Ref KPPN.

    **Error yang mungkin terjadi:**
    - `422`: Jika format input tidak sesuai skema.
    """
    new_data = RefKPPN(
        kode = payload.kode,
        nama = payload.nama,
        created_by = current_user.id
    )
    db.add(new_data)
    await commit_or_raise_unique_conflict(db)
    await db.refresh(new_data)
    return new_data


@router.put("/update/{id}", response_model=RefKPPNResponse)
async def update_ref_kppn(id:str, payload:RefKPPNCreate, db:AsyncSession=Depends(get_db)):
    """
    ## Mengubah Ref KPPN
    Mengubah data item Ref KPPN di dalam sistem.

    **Key Path:**
    - `id`: **String**, Di ambil dari `id` data item yang akan kita ubah.

    **Parameter:**
    *(Parameter dapat dihapus jika tidak diperlukan)*
    - `kode`: **String**, harus unik (sebaiknya di ambil dari `id` tabel referensi BKN).
    - `nama`: **String**, Nama Ref KPPN.
   
    **Error yang mungkin terjadi:**
    - `422`: Jika format input tidak sesuai skema.
    - `404`: Jika Id dari data yang akan diupdate tidak ditemukan.
    """
    query = select(RefKPPN).where(RefKPPN.id == id)
    result = await db.execute(query)
    db_data = result.scalar_one_or_none()

    if not db_data:
        raise HTTPException(status_code=404, detail="Id dari data yang anda pilih tidak ditemukan")

    update_data = payload.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        if hasattr(db_data, key):
            setattr(db_data, key, value)

    await commit_or_raise_unique_conflict(db)
    await db.refresh(db_data)
    return db_data


@router.delete("/delete/{id}")
async def delete_ref_kppn(id:str, db:AsyncSession=Depends(get_db)):
    """
    ## Menghapus Ref KPPN
    Menghapus data item Ref KPPN di dalam sistem.

    **Key Path:**
    - `id`: **String**, Di ambil dari `id` data item yang akan kita ubah.

    **Error yang mungkin terjadi:**
    - `422`: Jika format input tidak sesuai skema.x
    - `404`: Jika Id dari data yang akan dihapus tidak ditemukan.
    """
    query = select(RefKPPN).where(RefKPPN.id == id)
    result = await db.execute(query)
    db_data = result.scalar_one_or_none()

    if not db_data:
        raise HTTPException(status_code=404, detail="Id dari data yang anda pilih tidak ditemukan")
    
    nama = db_data.nama
    await db.delete(db_data)
    await commit_or_raise_unique_conflict(db)
    return {
        "message" : f"Referensi KPPN : '{nama}', telah dihapus"
    }
