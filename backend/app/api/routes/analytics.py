"""
Analytics and Statistics API Routes
"""
from typing import Any

from fastapi import APIRouter

from app.api.deps import CurrentUser, SessionDep
from app.models import DashboardStatistics
from app.crud import get_dashboard_statistics

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/dashboard", response_model=DashboardStatistics)
def get_dashboard_stats(
    session: SessionDep,
    current_user: CurrentUser,
) -> Any:
    """
    Get dashboard statistics including user and item metrics.
    Admins see global stats, regular users see their own stats.
    """
    stats = get_dashboard_statistics(
        session=session,
        user_id=current_user.id,
        is_superuser=current_user.is_superuser,
    )
    return stats
