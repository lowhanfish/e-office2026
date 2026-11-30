from fastapi import APIRouter, Depends, HTTPException


from app.models.simpeg.master.models import RefSubJabatan, KelJabatan, JenisJabatan, RumpunJabatanJF
from .schema import RefSubJabatanResponse, RefSubJabatanCreate, RefSubJabatanResponseList
from app.db.session_simpeg import get_db
from app.db.transaction import commit_or_raise_unique_conflict
from app.api.deps import get_current_user

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession


router = APIRouter()


def base_query(search : str | None, ref_kel_jabatan_id : str | None):
    query = select(
        *RefSubJabatan.__table__.c,
        KelJabatan.nama.label("ref_kel_jabatan_nama"),
        JenisJabatan.nama.label("ref_jns_jabatan_nama"),
        RumpunJabatanJF.nama.label("ref_rumpun_jabatan_nama")
    )
    query = query.outerjoin(KelJabatan, KelJabatan.kode == RefSubJabatan.ref_kel_jabatan_id)
    query = query.outerjoin(JenisJabatan, JenisJabatan.kode == KelJabatan.ref_jns_jabatan_id)
    query = query.outerjoin(RumpunJabatanJF, RumpunJabatanJF.kode == KelJabatan.ref_rumpun_jabatan_id)

    if search:
        query = query.where(RefSubJabatan.nama.ilike(f"%{search}%"))
    if ref_kel_jabatan_id:
        query = query.where(RefSubJabatan.ref_kel_jabatan_id == ref_kel_jabatan_id)

    return query


async def check_kel_jabatan(db : AsyncSession, kode : str):
    result = await db.execute(select(KelJabatan.id).where(KelJabatan.kode == kode))
    if result.first() is None:
        raise HTTPException(status_code=422, detail="Kelompok jabatan tidak ditemukan..!")


@router.get("/option", response_model=list[RefSubJabatanResponse])
async def option(
    skip : int = 0,
    limit : int = 100,
    search : str | None = None,
    ref_kel_jabatan_id : str | None = None,
    db : AsyncSession = Depends(get_db)
):
    query = base_query(search, ref_kel_jabatan_id)
    query = query.order_by(RefSubJabatan.nama).offset(skip).limit(limit)

    result = await db.execute(query)
    return result.mappings().all()


@router.get("/read", response_model=RefSubJabatanResponseList)
async def read(
    skip : int = 0,
    limit : int = 100,
    search : str | None = None,
    ref_kel_jabatan_id : str | None = None,
    db : AsyncSession = Depends(get_db)
):
    query = base_query(search, ref_kel_jabatan_id)

    total_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(total_query)
    total = total_result.scalar_one()

    query = query.order_by(RefSubJabatan.created_at, RefSubJabatan.nama).offset(skip).limit(limit)

    result = await db.execute(query)
    data = result.mappings().all()

    return {
        "skip" : skip,
        "limit" : limit,
        "total" : total,
        "data" : data,
    }


@router.post("/create", response_model=RefSubJabatanResponse)
async def create(
    payload : RefSubJabatanCreate,
    db : AsyncSession = Depends(get_db),
    user = Depends(get_current_user)
):
    await check_kel_jabatan(db, payload.ref_kel_jabatan_id)

    new_data = RefSubJabatan(
        **payload.model_dump(),
        created_by = user.id
    )

    db.add(new_data)
    await commit_or_raise_unique_conflict(db)
    await db.refresh(new_data)
    return new_data


@router.patch("/update/{id}", response_model=RefSubJabatanResponse)
async def update(
    id: str,
    payload : RefSubJabatanCreate,
    db : AsyncSession = Depends(get_db)
):
    query = select(RefSubJabatan).where(RefSubJabatan.id == id)
    result = await db.execute(query)
    data_db = result.scalar_one_or_none()

    if not data_db:
        raise HTTPException(status_code=404, detail="Id dari data yang akan anda update tidak ditemukan..!")

    await check_kel_jabatan(db, payload.ref_kel_jabatan_id)

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(data_db, key, value)

    await commit_or_raise_unique_conflict(db)
    await db.refresh(data_db)
    return data_db


@router.delete("/delete/{id}")
async def delete(
    id: str,
    db : AsyncSession = Depends(get_db)
):
    query = select(RefSubJabatan).where(RefSubJabatan.id == id)
    result = await db.execute(query)
    data_db = result.scalar_one_or_none()

    if not data_db:
        raise HTTPException(status_code=404, detail="Id dari data yang akan anda hapus tidak ditemukan..!")

    nama = data_db.nama

    await db.delete(data_db)
    await db.commit()

    return  {
        "message" : f"Data Ref Sub Jabatan : '{nama}' berhasil dihapus"
    }
