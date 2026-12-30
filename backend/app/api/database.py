
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.database import get_db

router = APIRouter()


@router.get("/database", tags=["Database"])
def database_health(db: Session = Depends(get_db)):
    try:
        result = db.execute(text("SELECT version()"))
        version = result.scalar_one()

        return {
            "database": "PostgreSQL",
            "status": "connected",
            "version": version,
        }

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail="Database connection unavailable",
        ) from exc
