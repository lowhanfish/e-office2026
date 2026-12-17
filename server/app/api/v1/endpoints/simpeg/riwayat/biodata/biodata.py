from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.simpeg.riwayat.models import Biodata
from app.models.simpeg.master.models import User
from .schema import CreateBiodata, ReadBiodata, ReadBiodataList
from app.db.session_simpeg import get_db
from app.api.deps import get_current_user
from app.db.transaction import commit_or_raise_unique_conflict

from typing import List

router = APIRouter()



@router.get("/option", response_model=List[ReadBiodata])
async def option(
    search : str | None = None,
    db : AsyncSession = Depends(get_db)
):
    pass


@router.get("/read", response_model=ReadBiodataList)
async def read(
    skip : int = 0,
    limit : int =100,
    search : str | None = None,
    db : AsyncSession = Depends(get_db),
    user : User = Depends(get_current_user)
):

    query = select(Biodata)

    if search:
        query = query.where(Biodata.nama.ilike(f"%{search}%"))

    query = query.order_by(Biodata.created_at).offset(skip).limit(limit)

    query_total = select(func.count()).select_from(query.subquery())
    result_total = await db.execute(query_total)
    
    total = result_total.scalar_one_or_none()
    result = await db.execute(query)
    data = result.scalars().all()

    return {
        "skip" : skip,
        "limit" : limit,
        "total" : total,
        "data" : data,
    }


@router.post("/create", response_model=CreateBiodata)
async def create(
    payload : CreateBiodata,
    db : AsyncSession = Depends(get_db),
    user : User = Depends(get_current_user)
):
    query = Biodata(
        **payload.model_dump(),
        created_by = user.id
    )

    db.add(query)
    await commit_or_raise_unique_conflict(db)
    await db.refresh(query)
    return query

@router.patch("/update/{id}", response_model=CreateBiodata)
async def update(
    id : str,
    payload : CreateBiodata,
    db : AsyncSession = Depends(get_db),
    user : User = Depends(get_current_user)
):
    pass


@router.delete("/delete/{id}")
async def delete(
    id : str,
    db : AsyncSession = Depends(get_db),
    user : User = Depends(get_current_user)
):
    pass
