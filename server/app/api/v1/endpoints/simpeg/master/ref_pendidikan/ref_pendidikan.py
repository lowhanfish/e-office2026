from app.db.transaction import commit_or_raise_unique_conflict
from fastapi import APIRouter, Depends, HTTPException
from .schema import RefPendidikanCreate, RefPendidikanResponse, RefPendidikanUpdate, RefPendidikanResponseList
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.api.deps import get_current_user
from sqlalchemy.future import select
from sqlalchemy import func
from app.models.simpeg.master.models import RefPendidikan, RefTKPendidikan


router = APIRouter()

@router.get("/read", response_model=RefPendidikanResponseList)
async def read_ref_pendidikan(
    skip : int = 0,
    limit : int = 100,
    search : str | None = None,
    db : AsyncSession = Depends(get_db)
):

    """
    ## Mengambil List Ref Pendidikan (per halaman)

    **Parameter:**
    - `skip`   : Int, jumlah data yang dilewati.
    - `limit`  : Int, jumlah data yang ditarik.
    - `search` : String, mencari berdasarkan nama pendidikan.

    **Error yang mungkin terjadi:**
    - `422`: Jika format input tidak sesuai skema.
    """

    query = select(
        *RefPendidikan.__table__.c,
        RefTKPendidikan.nama.label("ref_tk_pendidikan_nama"),
        RefTKPendidikan.group_tk_pend_nm.label("group_tk_pend_nm")
    )
    query = query.outerjoin(RefTKPendidikan, RefTKPendidikan.kode == RefPendidikan.ref_tk_pendidikan_id)

    if search:
        query = query.where(RefPendidikan.nama.ilike(f"%{search}%"))

    total_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(total_query)
    total = total_result.scalar_one()

    query = query.order_by(RefPendidikan.created_at, RefPendidikan.kode).offset(skip).limit(limit)
    result = await db.execute(query)

    return {
        "skip" : skip,
        "limit" : limit,
        "total" : total,
        "data" : result.mappings().all(),
    }


@router.post("/create", response_model=RefPendidikanResponse)
async def create_ref_pendidikan(payload: RefPendidikanCreate, db: AsyncSession = Depends(get_db), current_user = Depends(get_current_user)):

    """
    ## Membuat Ref Pendidikan
    Menambahkan data Ref Pendidikan baru ke dalam sistem.

    **Parameter:**
    - `kode`: **String**, harus unik (sebaiknya di ambil dari `id` tabel referensi BKN).
    - `nama`: **String**, Nama Ref Pendidikan.
    - `ref_tk_pendidikan_id`: **String**, Di ambil dari kode pada tabel ref_tk_pendidikan (Referensi Tk Pendidikan).
    - `status`: **Bool**, 1 = Aktif, 0 = Tidak Aktif.
   
    **Error yang mungkin terjadi:**
    - `422`: Jika format input tidak sesuai skema.
    """

    new_data = RefPendidikan(
        ref_tk_pendidikan_id = payload.ref_tk_pendidikan_id,
        kode = payload.kode,
        nama = payload.nama,
        status = payload.status,
        created_by = current_user.id,
    )

    db.add(new_data)
    await commit_or_raise_unique_conflict(db)
    await db.refresh(new_data)
    return new_data


@router.put("/update/{id}", response_model = RefPendidikanResponse)
async def update_ref_pendidikan(id:str, payload:RefPendidikanUpdate, db:AsyncSession = Depends(get_db)):
    
    """
    ## Mengubah Ref Pendidikan
    Mengubah data item Ref Pendidikan di dalam sistem.

    **Key Path:**
    - `id`: **String**, Di ambil dari `id` data item yang akan kita ubah.

    **Parameter:**
    *(Parameter dapat dihapus jika tidak diperlukan)*
    - `kode`: **String**, harus unik (sebaiknya di ambil dari `id` tabel referensi BKN).
    - `nama`: **String**, Nama Ref Pendidikan.
    - `ref_tk_pendidikan_id`: **String**, Di ambil dari kode pada tabel ref_tk_pendidikan (Referensi Tk Pendidikan).
    - `status`: **Bool**, 1 = Aktif, 0 = Tidak Aktif.
   
    **Error yang mungkin terjadi:**
    - `422`: Jika format input tidak sesuai skema.
    """

    query = select(RefPendidikan).where(RefPendidikan.id == id)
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
async def delete_ref_pendidikan(id:str, db:AsyncSession = Depends(get_db)):

    """
    ## Menghapus Ref Pendidikan
    Menghapus data item Ref Pendidikan di dalam sistem.

    **Key Path:**
    - `id`: **String**, Di ambil dari `id` data item yang akan kita ubah.

    **Error yang mungkin terjadi:**
    - `422`: Jika format input tidak sesuai skema.
    """

    query = select(RefPendidikan).where(RefPendidikan.id == id)
    result = await db.execute(query)
    db_data = result.scalar_one_or_none()

    if not db_data:
        raise HTTPException(status_code=404, detail="Id dari data yang anda pilih tidak ditemukan")
    
    nama = db_data.nama

    await db.delete(db_data)
    await commit_or_raise_unique_conflict(db)
    return {"message": f"Ref Pendidikan {nama} berhasil dihapus"}
 

