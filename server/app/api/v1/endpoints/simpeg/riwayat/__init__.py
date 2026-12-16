from fastapi import APIRouter
from .pendidikan import pendidikan_router


from .biodata import biodata


riwayat_router = APIRouter()


riwayat_router.include_router(
    pendidikan_router,
    prefix="/pendidikan"
)

riwayat_router.include_router(biodata.router, prefix="/biodata")