from fastapi import APIRouter, Depends, HTTPException


from app.models.simpeg.master.models import RefKelPenghargaan
from .schema import RefKelPenghargaanResponse, RefKelPenghargaanCreate, RefKelPenghargaanResponseList
from app.db.session_simpeg import get_db
from app.db.transaction import commit_or_raise_unique_conflict
from app.api.deps import get_current_user

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession


router = APIRouter()


def base_query(search : str | None):
    query = select(*RefKelPenghargaan.__table__.c)

    if search:
        query = query.where(RefKelPenghargaan.nama.ilike(f"%{search}%"))

    return query


@router.get("/option", response_model=list[RefKelPenghargaanResponse])
async def option(
    skip : int = 0,
    limit : int = 100,
    search : str | None = None,
    db : AsyncSession = Depends(get_db)
):
    query = base_query(search)
    query = query.order_by(RefKelPenghargaan.nama).offset(skip).limit(limit)

    result = await db.execute(query)
    return result.mappings().all()


@router.get("/read", response_model=RefKelPenghargaanResponseList)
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

    query = query.order_by(RefKelPenghargaan.created_at, RefKelPenghargaan.kode).offset(skip).limit(limit)

    result = await db.execute(query)
    data = result.mappings().all()

    return {
        "skip" : skip,
        "limit" : limit,
        "total" : total,
        "data" : data,
    }


@router.post("/create", response_model=RefKelPenghargaanResponse)
async def create(
    payload : RefKelPenghargaanCreate,
    db : AsyncSession = Depends(get_db),
    user = Depends(get_current_user)
):
    new_data = RefKelPenghargaan(
        **payload.model_dump(),
        created_by = user.id
    )

    db.add(new_data)
    await commit_or_raise_unique_conflict(db)
    await db.refresh(new_data)
    return new_data


@router.patch("/update/{id}", response_model=RefKelPenghargaanResponse)
async def update(
    id: str,
    payload : RefKelPenghargaanCreate,
    db : AsyncSession = Depends(get_db)
):
    query = select(RefKelPenghargaan).where(RefKelPenghargaan.id == id)
    result = await db.execute(query)
    data_db = result.scalar_one_or_none()

    if not data_db:
        raise HTTPException(status_code=404, detail="Id dari data yang akan anda update tidak ditemukan..!")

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
    query = select(RefKelPenghargaan).where(RefKelPenghargaan.id == id)
    result = await db.execute(query)
    data_db = result.scalar_one_or_none()

    if not data_db:
        raise HTTPException(status_code=404, detail="Id dari data yang akan anda hapus tidak ditemukan..!")

    nama = data_db.nama

    await db.delete(data_db)
    await db.commit()

    return  {
        "message" : f"Data Kelompok Penghargaan : '{nama}' berhasil dihapus"
    }
