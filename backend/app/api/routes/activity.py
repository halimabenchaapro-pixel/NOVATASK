"""
Activity Log API Routes
"""
from typing import Any

from fastapi import APIRouter
from sqlmodel import select, func

from app.api.deps import CurrentUser, SessionDep
from app.models import ActivityLog, ActivityLogsPublic
from app.crud import get_activity_logs

router = APIRouter(prefix="/activity", tags=["activity"])


@router.get("/", response_model=ActivityLogsPublic)
def read_activity_logs(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve activity logs.
    Admins see all logs, regular users see only their own.
    """
    # Get logs
    if current_user.is_superuser:
        logs = get_activity_logs(session=session, skip=skip, limit=limit)
        count = session.exec(select(func.count()).select_from(ActivityLog)).one()
    else:
        logs = get_activity_logs(
            session=session, skip=skip, limit=limit, user_id=current_user.id
        )
        count = session.exec(
            select(func.count())
            .select_from(ActivityLog)
            .where(ActivityLog.user_id == current_user.id)
        ).one()

    return ActivityLogsPublic(data=logs, count=count)
