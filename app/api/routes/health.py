from fastapi import APIRouter

from app.db.database import check_db_connection

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict[str, bool | str]:
    db_ok = check_db_connection()
    status = "ok" if db_ok else "degraded"
    return {"status": status, "database": db_ok}
