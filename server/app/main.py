from fastapi import Depends, FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router
from app.api.deps import get_current_user


app = FastAPI(
    title="e-Office Konawe Selatan",
    description="Backend e-Office Konawe Selatan",
    version="3.0"
)

@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError):
    return JSONResponse(
        status_code=409,
        content={"detail": "Data masih dipakai data lain, nilainya sudah ada, atau data rujukannya tidak ditemukan"},
    )


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3001",
        "http://localhost:3002",
        "http://127.0.0.1:3002",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    api_router,
    prefix="/api/v1"
)



@app.get("/", dependencies=[Depends(get_current_user)])
async def root():
    return {
        "message": "Welcome to e-Office Gateway",
        "status": "Online"
    }
