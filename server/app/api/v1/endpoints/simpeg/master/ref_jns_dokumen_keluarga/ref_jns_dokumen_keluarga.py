from fastapi import APIRouter, Depends, HTTPException


from app.models.simpeg.master.models import RefJnsDokumenKeluarga
from .schema import RefJnsDokumenKeluargaResponse, RefJnsDokumenKeluargaCreate, RefJnsDokumenKeluargaResponseList
from app.db.session_simpeg import get_db
from app.db.transaction import commit_or_raise_unique_conflict
from app.api.deps import get_current_user

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession


router = APIRouter()


def base_query(search : str | None):
    query = select(*RefJnsDokumenKeluarga.__table__.c)

    if search:
        query = query.where(RefJnsDokumenKeluarga.nama.ilike(f"%{search}%"))

    return query


@router.get("/option", response_model=list[RefJnsDokumenKeluargaResponse])
async def option(
    skip : int = 0,
    limit : int = 100,
    search : str | None = None,
    db : AsyncSession = Depends(get_db)
):
    query = base_query(search)
    query = query.order_by(RefJnsDokumenKeluarga.nama).offset(skip).limit(limit)

    result = await db.execute(query)
    return result.mappings().all()


@router.get("/read", response_model=RefJnsDokumenKeluargaResponseList)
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

    query = query.order_by(RefJnsDokumenKeluarga.created_at, RefJnsDokumenKeluarga.kode).offset(skip).limit(limit)

    result = await db.execute(query)
    data = result.mappings().all()

    return {
        "skip" : skip,
        "limit" : limit,
        "total" : total,
        "data" : data,
    }


@router.post("/create", response_model=RefJnsDokumenKeluargaResponse)
async def create(
    payload : RefJnsDokumenKeluargaCreate,
    db : AsyncSession = Depends(get_db),
    user = Depends(get_current_user)
):
    new_data = RefJnsDokumenKeluarga(
        **payload.model_dump(),
        created_by = user.id
    )

    db.add(new_data)
    await commit_or_raise_unique_conflict(db)
    await db.refresh(new_data)
    return new_data


@router.patch("/update/{id}", response_model=RefJnsDokumenKeluargaResponse)
async def update(
    id: str,
    payload : RefJnsDokumenKeluargaCreate,
    db : AsyncSession = Depends(get_db)
):
    query = select(RefJnsDokumenKeluarga).where(RefJnsDokumenKeluarga.id == id)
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
    query = select(RefJnsDokumenKeluarga).where(RefJnsDokumenKeluarga.id == id)
    result = await db.execute(query)
    data_db = result.scalar_one_or_none()

    if not data_db:
        raise HTTPException(status_code=404, detail="Id dari data yang akan anda hapus tidak ditemukan..!")

    nama = data_db.nama

    await db.delete(data_db)
    await db.commit()

    return  {
        "message" : f"Data Jenis Dokumen Anak/Pasangan : '{nama}' berhasil dihapus"
    }
