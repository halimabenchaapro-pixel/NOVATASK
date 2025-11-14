import uuid
from datetime import datetime, date
from typing import Any

from pydantic import EmailStr
from sqlmodel import Field, Relationship, SQLModel, Column, JSON


# Shared properties
class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True, max_length=255)
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = Field(default=None, max_length=255)
    profile_picture: str | None = Field(default=None, max_length=500)
    timezone: str = Field(default="UTC", max_length=50)
    language: str = Field(default="en", max_length=10)


# Properties to receive via API on creation
class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)


class UserRegister(SQLModel):
    email: EmailStr = Field(max_length=255)
    password: str = Field(min_length=8, max_length=128)
    full_name: str | None = Field(default=None, max_length=255)


# Properties to receive via API on update, all are optional
class UserUpdate(UserBase):
    email: EmailStr | None = Field(default=None, max_length=255)  # type: ignore
    password: str | None = Field(default=None, min_length=8, max_length=128)


class UserUpdateMe(SQLModel):
    full_name: str | None = Field(default=None, max_length=255)
    email: EmailStr | None = Field(default=None, max_length=255)
    profile_picture: str | None = Field(default=None, max_length=500)


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    notification_preferences: dict[str, Any] = Field(
        default_factory=lambda: {
            "email_task_assigned": True,
            "email_task_due": True,
            "email_mention": True,
            "email_comment": True,
            "email_daily_digest": False,
        },
        sa_column=Column(JSON),
    )
    items: list["Item"] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"}
    )
    teams: list["TeamMember"] = Relationship(back_populates="user", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID


class UsersPublic(SQLModel):
    data: list[UserPublic]
    count: int


# Shared properties
class ItemBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=1000)
    category: str | None = Field(default=None, max_length=100)
    priority: str = Field(default="medium", max_length=20)  # low, medium, high, urgent
    status: str = Field(default="todo", max_length=20)  # todo, in_progress, completed, archived
    due_date: date | None = None
    recurring: str | None = Field(default=None, max_length=20)  # daily, weekly, monthly, yearly
    reminder_hours: int | None = None  # hours before due_date to send reminder


# Properties to receive on item creation
class ItemCreate(ItemBase):
    tags: list[str] | None = None


# Properties to receive on item update
class ItemUpdate(ItemBase):
    title: str | None = Field(default=None, min_length=1, max_length=255)  # type: ignore
    tags: list[str] | None = None


# Database model, database table inferred from class name
class Item(ItemBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    owner_id: uuid.UUID = Field(
        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    assigned_to: uuid.UUID | None = Field(default=None, foreign_key="user.id")
    team_id: uuid.UUID | None = Field(default=None, foreign_key="team.id", ondelete="SET NULL")
    parent_item_id: uuid.UUID | None = Field(default=None, foreign_key="item.id")  # for dependencies
    tags: list[str] = Field(default_factory=list, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "[Item.owner_id]"}
    )
    comments: list["Comment"] = Relationship(back_populates="item", cascade_delete=True)
    files: list["FileAttachment"] = Relationship(back_populates="item", cascade_delete=True)


# Properties to return via API, id is always required
class ItemPublic(ItemBase):
    id: uuid.UUID
    owner_id: uuid.UUID
    assigned_to: uuid.UUID | None
    team_id: uuid.UUID | None
    parent_item_id: uuid.UUID | None
    tags: list[str]
    created_at: datetime
    updated_at: datetime


class ItemsPublic(SQLModel):
    data: list[ItemPublic]
    count: int


# Generic message
class Message(SQLModel):
    message: str


# JSON payload containing access token
class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"


# Contents of JWT token
class TokenPayload(SQLModel):
    sub: str | None = None


class NewPassword(SQLModel):
    token: str
    new_password: str = Field(min_length=8, max_length=128)


# Activity Log for audit trail
class ActivityLogBase(SQLModel):
    action: str = Field(max_length=100)  # e.g., "created_item", "updated_user", "deleted_item"
    entity_type: str = Field(max_length=50)  # e.g., "item", "user"
    entity_id: str = Field(max_length=255)
    details: dict[str, Any] | None = Field(default=None, sa_column=Column(JSON))


class ActivityLog(ActivityLogBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id", nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class ActivityLogPublic(ActivityLogBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime


class ActivityLogsPublic(SQLModel):
    data: list[ActivityLogPublic]
    count: int


# Analytics/Statistics models
class ItemStatistics(SQLModel):
    total_items: int
    by_status: dict[str, int]
    by_category: dict[str, int]
    by_priority: dict[str, int]
    recent_activity: int


class UserStatistics(SQLModel):
    total_users: int
    active_users: int
    inactive_users: int
    admin_users: int


class DashboardStatistics(SQLModel):
    user_stats: UserStatistics
    item_stats: ItemStatistics


# =============================================================================
# TEAM COLLABORATION MODELS
# =============================================================================

# Team/Workspace models
class TeamBase(SQLModel):
    name: str = Field(min_length=1, max_length=255)
    description: str | None = Field(default=None, max_length=1000)


class TeamCreate(TeamBase):
    pass


class TeamUpdate(TeamBase):
    name: str | None = Field(default=None, min_length=1, max_length=255)  # type: ignore


class Team(TeamBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_by: uuid.UUID = Field(foreign_key="user.id", nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    members: list["TeamMember"] = Relationship(back_populates="team", cascade_delete=True)


class TeamPublic(TeamBase):
    id: uuid.UUID
    created_by: uuid.UUID
    created_at: datetime
    member_count: int = 0  # will be calculated


class TeamsPublic(SQLModel):
    data: list[TeamPublic]
    count: int


# Team membership
class TeamMemberBase(SQLModel):
    role: str = Field(default="member", max_length=50)  # owner, admin, member, viewer


class TeamMemberCreate(TeamMemberBase):
    user_id: uuid.UUID


class TeamMember(TeamMemberBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    team_id: uuid.UUID = Field(foreign_key="team.id", nullable=False, ondelete="CASCADE")
    user_id: uuid.UUID = Field(foreign_key="user.id", nullable=False, ondelete="CASCADE")
    joined_at: datetime = Field(default_factory=datetime.utcnow)
    team: Team | None = Relationship(back_populates="members")
    user: User | None = Relationship(back_populates="teams")


class TeamMemberPublic(TeamMemberBase):
    id: uuid.UUID
    team_id: uuid.UUID
    user_id: uuid.UUID
    joined_at: datetime


class TeamMembersPublic(SQLModel):
    data: list[TeamMemberPublic]
    count: int


# =============================================================================
# FILE ATTACHMENT MODELS
# =============================================================================

class FileAttachmentBase(SQLModel):
    filename: str = Field(max_length=255)
    file_size: int  # in bytes
    file_type: str = Field(max_length=100)  # MIME type


class FileAttachmentCreate(FileAttachmentBase):
    file_path: str = Field(max_length=500)


class FileAttachment(FileAttachmentBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", nullable=False, ondelete="CASCADE")
    file_path: str = Field(max_length=500)  # relative path to uploads directory
    uploaded_by: uuid.UUID = Field(foreign_key="user.id", nullable=False)
    uploaded_at: datetime = Field(default_factory=datetime.utcnow)
    item: Item | None = Relationship(back_populates="files")


class FileAttachmentPublic(FileAttachmentBase):
    id: uuid.UUID
    item_id: uuid.UUID
    uploaded_by: uuid.UUID
    uploaded_at: datetime


class FileAttachmentsPublic(SQLModel):
    data: list[FileAttachmentPublic]
    count: int


# =============================================================================
# COMMENT MODELS
# =============================================================================

class CommentBase(SQLModel):
    content: str = Field(min_length=1, max_length=2000)


class CommentCreate(CommentBase):
    pass


class CommentUpdate(CommentBase):
    pass


class Comment(CommentBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", nullable=False, ondelete="CASCADE")
    user_id: uuid.UUID = Field(foreign_key="user.id", nullable=False, ondelete="CASCADE")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    item: Item | None = Relationship(back_populates="comments")


class CommentPublic(CommentBase):
    id: uuid.UUID
    item_id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime


class CommentsPublic(SQLModel):
    data: list[CommentPublic]
    count: int


# =============================================================================
# NOTIFICATION MODELS
# =============================================================================

class NotificationBase(SQLModel):
    type: str = Field(max_length=50)  # task_assigned, task_due, mention, comment, task_updated
    title: str = Field(max_length=255)
    message: str = Field(max_length=1000)
    related_item_id: uuid.UUID | None = None


class NotificationCreate(NotificationBase):
    user_id: uuid.UUID


class Notification(NotificationBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id", nullable=False, ondelete="CASCADE")
    is_read: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)


class NotificationPublic(NotificationBase):
    id: uuid.UUID
    user_id: uuid.UUID
    is_read: bool
    created_at: datetime


class NotificationsPublic(SQLModel):
    data: list[NotificationPublic]
    count: int


# Notification preferences update
class NotificationPreferencesUpdate(SQLModel):
    email_task_assigned: bool | None = None
    email_task_due: bool | None = None
    email_mention: bool | None = None
    email_comment: bool | None = None
    email_daily_digest: bool | None = None
