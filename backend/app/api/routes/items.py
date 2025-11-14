import uuid
from typing import Any
from datetime import datetime
import csv
import json
from io import StringIO

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import StreamingResponse
from sqlmodel import func, select, col, or_

from app.api.deps import CurrentUser, SessionDep
from app.models import Item, ItemCreate, ItemPublic, ItemsPublic, ItemUpdate, Message
from app.crud import create_activity_log, update_item as crud_update_item

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
    search: str | None = None,
    category: str | None = None,
    status: str | None = None,
    priority: str | None = None,
) -> Any:
    """
    Retrieve items with optional filtering and search.
    """
    # Base query
    if current_user.is_superuser:
        statement = select(Item)
        count_statement = select(func.count()).select_from(Item)
    else:
        statement = select(Item).where(Item.owner_id == current_user.id)
        count_statement = (
            select(func.count())
            .select_from(Item)
            .where(Item.owner_id == current_user.id)
        )

    # Apply filters
    if search:
        search_filter = or_(
            col(Item.title).contains(search),
            col(Item.description).contains(search) if Item.description else False,
        )
        statement = statement.where(search_filter)
        count_statement = count_statement.where(search_filter)

    if category:
        statement = statement.where(Item.category == category)
        count_statement = count_statement.where(Item.category == category)

    if status:
        statement = statement.where(Item.status == status)
        count_statement = count_statement.where(Item.status == status)

    if priority:
        statement = statement.where(Item.priority == priority)
        count_statement = count_statement.where(Item.priority == priority)

    # Get count and items
    count = session.exec(count_statement).one()
    statement = statement.order_by(col(Item.created_at).desc()).offset(skip).limit(limit)
    items = session.exec(statement).all()

    return ItemsPublic(data=items, count=count)


@router.get("/{id}", response_model=ItemPublic)
def read_item(session: SessionDep, current_user: CurrentUser, id: uuid.UUID) -> Any:
    """
    Get item by ID.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != current_user.id):
        raise HTTPException(status_code=400, detail="Not enough permissions")
    return item


@router.post("/", response_model=ItemPublic)
def create_item(
    *, session: SessionDep, current_user: CurrentUser, item_in: ItemCreate
) -> Any:
    """
    Create new item.
    """
    item = Item.model_validate(item_in, update={"owner_id": current_user.id})
    session.add(item)
    session.commit()
    session.refresh(item)

    # Log activity
    create_activity_log(
        session=session,
        user_id=current_user.id,
        action="created_item",
        entity_type="item",
        entity_id=str(item.id),
        details={"title": item.title, "category": item.category, "priority": item.priority},
    )

    return item


@router.put("/{id}", response_model=ItemPublic)
def update_item(
    *,
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    item_in: ItemUpdate,
) -> Any:
    """
    Update an item.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != current_user.id):
        raise HTTPException(status_code=400, detail="Not enough permissions")

    # Use the CRUD function that updates the timestamp
    item = crud_update_item(session=session, db_item=item, item_in=item_in)

    # Log activity
    create_activity_log(
        session=session,
        user_id=current_user.id,
        action="updated_item",
        entity_type="item",
        entity_id=str(item.id),
        details={"title": item.title, "status": item.status},
    )

    return item


@router.delete("/{id}")
def delete_item(
    session: SessionDep, current_user: CurrentUser, id: uuid.UUID
) -> Message:
    """
    Delete an item.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != current_user.id):
        raise HTTPException(status_code=400, detail="Not enough permissions")

    # Log activity before deletion
    create_activity_log(
        session=session,
        user_id=current_user.id,
        action="deleted_item",
        entity_type="item",
        entity_id=str(item.id),
        details={"title": item.title, "category": item.category},
    )

    session.delete(item)
    session.commit()
    return Message(message="Item deleted successfully")


@router.get("/export/csv")
def export_items_csv(
    session: SessionDep,
    current_user: CurrentUser,
) -> StreamingResponse:
    """
    Export user's items to CSV format.
    """
    # Get user's items
    if current_user.is_superuser:
        statement = select(Item)
    else:
        statement = select(Item).where(Item.owner_id == current_user.id)

    items = session.exec(statement).all()

    # Create CSV
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "ID", "Title", "Description", "Category", "Priority", "Status",
        "Tags", "Created At", "Updated At"
    ])

    for item in items:
        writer.writerow([
            str(item.id),
            item.title,
            item.description or "",
            item.category or "",
            item.priority,
            item.status,
            ",".join(item.tags) if item.tags else "",
            item.created_at.isoformat(),
            item.updated_at.isoformat(),
        ])

    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=items_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"}
    )


@router.get("/export/json")
def export_items_json(
    session: SessionDep,
    current_user: CurrentUser,
) -> StreamingResponse:
    """
    Export user's items to JSON format.
    """
    # Get user's items
    if current_user.is_superuser:
        statement = select(Item)
    else:
        statement = select(Item).where(Item.owner_id == current_user.id)

    items = session.exec(statement).all()

    # Convert to dict
    items_data = []
    for item in items:
        items_data.append({
            "id": str(item.id),
            "title": item.title,
            "description": item.description,
            "category": item.category,
            "priority": item.priority,
            "status": item.status,
            "tags": item.tags,
            "created_at": item.created_at.isoformat(),
            "updated_at": item.updated_at.isoformat(),
            "owner_id": str(item.owner_id),
        })

    json_str = json.dumps(items_data, indent=2)

    return StreamingResponse(
        iter([json_str]),
        media_type="application/json",
        headers={"Content-Disposition": f"attachment; filename=items_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"}
    )
