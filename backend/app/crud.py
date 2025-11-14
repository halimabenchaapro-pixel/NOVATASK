import uuid
from typing import Any
from datetime import datetime

from sqlmodel import Session, select, func, col

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemCreate,
    ItemUpdate,
    User,
    UserCreate,
    UserUpdate,
    ActivityLog,
    ItemStatistics,
    UserStatistics,
    DashboardStatistics,
)


def create_user(*, session: Session, user_create: UserCreate) -> User:
    db_obj = User.model_validate(
        user_create, update={"hashed_password": get_password_hash(user_create.password)}
    )
    session.add(db_obj)
    session.commit()
    session.refresh(db_obj)
    return db_obj


def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
    user_data = user_in.model_dump(exclude_unset=True)
    extra_data = {}
    if "password" in user_data:
        password = user_data["password"]
        hashed_password = get_password_hash(password)
        extra_data["hashed_password"] = hashed_password
    db_user.sqlmodel_update(user_data, update=extra_data)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user


def get_user_by_email(*, session: Session, email: str) -> User | None:
    statement = select(User).where(User.email == email)
    session_user = session.exec(statement).first()
    return session_user


def authenticate(*, session: Session, email: str, password: str) -> User | None:
    db_user = get_user_by_email(session=session, email=email)
    if not db_user:
        return None
    if not verify_password(password, db_user.hashed_password):
        return None
    return db_user


def create_item(*, session: Session, item_in: ItemCreate, owner_id: uuid.UUID) -> Item:
    db_item = Item.model_validate(item_in, update={"owner_id": owner_id})
    session.add(db_item)
    session.commit()
    session.refresh(db_item)
    return db_item


def update_item(*, session: Session, db_item: Item, item_in: ItemUpdate) -> Item:
    item_data = item_in.model_dump(exclude_unset=True)
    db_item.sqlmodel_update(item_data)
    db_item.updated_at = datetime.utcnow()
    session.add(db_item)
    session.commit()
    session.refresh(db_item)
    return db_item


# Activity Log CRUD
def create_activity_log(
    *,
    session: Session,
    user_id: uuid.UUID,
    action: str,
    entity_type: str,
    entity_id: str,
    details: dict[str, Any] | None = None,
) -> ActivityLog:
    db_log = ActivityLog(
        user_id=user_id,
        action=action,
        entity_type=entity_type,
        entity_id=str(entity_id),
        details=details,
    )
    session.add(db_log)
    session.commit()
    session.refresh(db_log)
    return db_log


def get_activity_logs(
    *, session: Session, skip: int = 0, limit: int = 100, user_id: uuid.UUID | None = None
) -> list[ActivityLog]:
    statement = select(ActivityLog).order_by(col(ActivityLog.created_at).desc())
    if user_id:
        statement = statement.where(ActivityLog.user_id == user_id)
    statement = statement.offset(skip).limit(limit)
    return list(session.exec(statement).all())


# Analytics/Statistics CRUD
def get_item_statistics(*, session: Session, owner_id: uuid.UUID | None = None) -> ItemStatistics:
    statement = select(Item)
    if owner_id:
        statement = statement.where(Item.owner_id == owner_id)

    items = list(session.exec(statement).all())
    total_items = len(items)

    # Count by status
    by_status: dict[str, int] = {}
    for item in items:
        by_status[item.status] = by_status.get(item.status, 0) + 1

    # Count by category
    by_category: dict[str, int] = {}
    for item in items:
        if item.category:
            by_category[item.category] = by_category.get(item.category, 0) + 1

    # Count by priority
    by_priority: dict[str, int] = {}
    for item in items:
        by_priority[item.priority] = by_priority.get(item.priority, 0) + 1

    # Recent activity (items created in last 7 days)
    recent_activity = sum(
        1 for item in items
        if (datetime.utcnow() - item.created_at).days <= 7
    )

    return ItemStatistics(
        total_items=total_items,
        by_status=by_status,
        by_category=by_category,
        by_priority=by_priority,
        recent_activity=recent_activity,
    )


def get_user_statistics(*, session: Session) -> UserStatistics:
    total_users = session.exec(select(func.count(User.id))).one()
    active_users = session.exec(
        select(func.count(User.id)).where(User.is_active == True)
    ).one()
    inactive_users = total_users - active_users
    admin_users = session.exec(
        select(func.count(User.id)).where(User.is_superuser == True)
    ).one()

    return UserStatistics(
        total_users=total_users,
        active_users=active_users,
        inactive_users=inactive_users,
        admin_users=admin_users,
    )


def get_dashboard_statistics(*, session: Session, user_id: uuid.UUID, is_superuser: bool) -> DashboardStatistics:
    user_stats = get_user_statistics(session=session) if is_superuser else None
    item_stats = get_item_statistics(session=session, owner_id=None if is_superuser else user_id)

    return DashboardStatistics(
        user_stats=user_stats if user_stats else UserStatistics(
            total_users=0, active_users=0, inactive_users=0, admin_users=0
        ),
        item_stats=item_stats,
    )
