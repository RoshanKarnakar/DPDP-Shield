
from fastapi import APIRouter, Depends

from app.core.dependencies import require_role
from app.models import User

router = APIRouter()


@router.get(
    "/dashboard",
    tags=["Administration"],
)
def admin_dashboard(
    current_user: User = Depends(require_role("admin")),
):
    return {
        "message": "Admin access granted",
        "admin_id": current_user.id,
        "email": current_user.email,
        "role": current_user.role,
    }
