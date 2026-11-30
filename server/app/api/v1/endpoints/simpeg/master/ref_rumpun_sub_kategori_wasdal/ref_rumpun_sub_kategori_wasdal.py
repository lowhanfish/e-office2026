from fastapi import APIRouter, Depends, HTTPException


from app.models.simpeg.master.models import RefRumpunSubKategoriWasdal, RefSubKategoriWasdal, RefKategoriDetailWasdal, RefKategoriWasdal
from .schema import RefRumpunSubKategoriWasdalResponse, RefRumpunSubKategoriWasdalCreate, RefRumpunSubKategoriWasdalResponseList
from app.db.session_simpeg import get_db
from app.db.transaction import commit_or_raise_unique_conflict
from app.api.deps import get_current_user

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession


router = APIRouter()


def base_query(search : str | None):
    query = select(
        *RefRumpunSubKategoriWasdal.__table__.c,
        RefSubKategoriWasdal.nama.label("ref_sub_kategori_wasdal_nama"),
        RefKategoriDetailWasdal.nama.label("ref_kategori_detail_wasdal_nama"),
        RefKategoriWasdal.nama.label("ref_kategori_wasdal_nama")
    )
    query = query.outerjoin(RefSubKategoriWasdal, RefSubKategoriWasdal.kode == RefRumpunSubKategoriWasdal.ref_sub_kategori_wasdal_id)
    query = query.outerjoin(RefKategoriDetailWasdal, RefKategoriDetailWasdal.kode == RefSubKategoriWasdal.ref_kategori_detail_wasdal_id)
    query = query.outerjoin(RefKategoriWasdal, RefKategoriWasdal.kode == RefKategoriDetailWasdal.ref_kategori_wasdal_id)

    if search:
        query = query.where(RefRumpunSubKategoriWasdal.nama.ilike(f"%{search}%"))

    return query


async def check_ref_sub_kategori_wasdal(db : AsyncSession, kode : str):
    result = await db.execute(select(RefSubKategoriWasdal.id).where(RefSubKategoriWasdal.kode == kode))
    if result.first() is None:
        raise HTTPException(status_code=422, detail="Sub Kategori Wasdal tidak ditemukan..!")


@router.get("/option", response_model=list[RefRumpunSubKategoriWasdalResponse])
async def option(
    skip : int = 0,
    limit : int = 100,
    search : str | None = None,
    db : AsyncSession = Depends(get_db)
):
    query = base_query(search)
    query = query.order_by(RefRumpunSubKategoriWasdal.nama).offset(skip).limit(limit)

    result = await db.execute(query)
    return result.mappings().all()


@router.get("/read", response_model=RefRumpunSubKategoriWasdalResponseList)
async def read(
    skip : int = 0,
    limit : int = 100,
    search : str | None = None,
    db : AsyncSession = Depends(get_db)
):
    query = base_query(search)

    total_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(total_query)
    total = total_result.scalar_one()

    query = query.order_by(RefRumpunSubKategoriWasdal.created_at, RefRumpunSubKategoriWasdal.kode).offset(skip).limit(limit)

    result = await db.execute(query)
    data = result.mappings().all()

    return {
        "skip" : skip,
        "limit" : limit,
        "total" : total,
        "data" : data,
    }


@router.post("/create", response_model=RefRumpunSubKategoriWasdalResponse)
async def create(
    payload : RefRumpunSubKategoriWasdalCreate,
    db : AsyncSession = Depends(get_db),
    user = Depends(get_current_user)
):
    await check_ref_sub_kategori_wasdal(db, payload.ref_sub_kategori_wasdal_id)

    new_data = RefRumpunSubKategoriWasdal(
        **payload.model_dump(),
        created_by = user.id
    )

    db.add(new_data)
    await commit_or_raise_unique_conflict(db)
    await db.refresh(new_data)
    return new_data


@router.patch("/update/{id}", response_model=RefRumpunSubKategoriWasdalResponse)
async def update(
    id: str,
    payload : RefRumpunSubKategoriWasdalCreate,
    db : AsyncSession = Depends(get_db)
):
    query = select(RefRumpunSubKategoriWasdal).where(RefRumpunSubKategoriWasdal.id == id)
    result = await db.execute(query)
    data_db = result.scalar_one_or_none()

    if not data_db:
        raise HTTPException(status_code=404, detail="Id dari data yang akan anda update tidak ditemukan..!")

    await check_ref_sub_kategori_wasdal(db, payload.ref_sub_kategori_wasdal_id)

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
    query = select(RefRumpunSubKategoriWasdal).where(RefRumpunSubKategoriWasdal.id == id)
    result = await db.execute(query)
    data_db = result.scalar_one_or_none()

    if not data_db:
        raise HTTPException(status_code=404, detail="Id dari data yang akan anda hapus tidak ditemukan..!")

    nama = data_db.nama

    await db.delete(data_db)
    await db.commit()

    return  {
        "message" : f"Data Rumpun Sub Kategori Wasdal : '{nama}' berhasil dihapus"
    }
