from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, future

from app.models.simpeg.riwayat.models import Biodata
from app.models.simpeg.master.models import User
from .schema import CreateBiodata, ReadBiodata, ReadBiodataList
from app.db.session_simpeg import get_db
from app.api.deps import get_current_user
from app.db.transaction import commit_or_raise_unique_conflict

from typing import List

router = APIRouter()



@router.get("/option", response_model=List[ReadBiodata])
async def read(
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
    pass


@router.get("/update/{id}", response_model=CreateBiodata)
async def read(
    id : str,
    payload : CreateBiodata,
    db : AsyncSession = Depends(get_db),
    user : User = Depends(get_current_user)
):
    query = Biodata(
        **payload.model_dump(),
        create_by = user.id
    )

    db.add(query)
    await commit_or_raise_unique_conflict(db)
    await db.refresh(query)
    return query


@router.get("/delete/{id}")
async def read(
    id : str,
    db : AsyncSession = Depends(get_db),
    user : User = Depends(get_current_user)
):
    pass
