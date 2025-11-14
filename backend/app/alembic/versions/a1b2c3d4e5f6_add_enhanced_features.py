"""add enhanced features

Revision ID: a1b2c3d4e5f6
Revises: 1a31ce608336
Create Date: 2025-01-07 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = 'a1b2c3d4e5f6'
down_revision = '1a31ce608336'
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Add profile_picture, timezone, and language to user table
    op.add_column('user', sa.Column('profile_picture', sqlmodel.sql.sqltypes.AutoString(length=500), nullable=True))
    op.add_column('user', sa.Column('timezone', sqlmodel.sql.sqltypes.AutoString(length=50), nullable=False, server_default='UTC'))
    op.add_column('user', sa.Column('language', sqlmodel.sql.sqltypes.AutoString(length=10), nullable=False, server_default='en'))
    op.add_column('user', sa.Column('notification_preferences', postgresql.JSON(astext_type=sa.Text()), nullable=False,
                                     server_default='{"email_task_assigned": true, "email_task_due": true, "email_mention": true, "email_comment": true, "email_daily_digest": false}'))

    # Modify item table description max_length
    op.alter_column('item', 'description',
               existing_type=sa.VARCHAR(length=255),
               type_=sa.VARCHAR(length=1000),
               existing_nullable=True)

    # Add new columns to item table
    op.add_column('item', sa.Column('category', sqlmodel.sql.sqltypes.AutoString(length=100), nullable=True))
    op.add_column('item', sa.Column('priority', sqlmodel.sql.sqltypes.AutoString(length=20), nullable=False, server_default='medium'))
    op.add_column('item', sa.Column('status', sqlmodel.sql.sqltypes.AutoString(length=20), nullable=False, server_default='todo'))
    op.add_column('item', sa.Column('tags', postgresql.JSON(astext_type=sa.Text()), nullable=False, server_default='[]'))
    op.add_column('item', sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')))
    op.add_column('item', sa.Column('updated_at', sa.DateTime(), nullable=False, server_default=sa.text('now()')))

    # Create activitylog table
    op.create_table('activitylog',
    sa.Column('action', sqlmodel.sql.sqltypes.AutoString(length=100), nullable=False),
    sa.Column('entity_type', sqlmodel.sql.sqltypes.AutoString(length=50), nullable=False),
    sa.Column('entity_id', sqlmodel.sql.sqltypes.AutoString(length=255), nullable=False),
    sa.Column('details', postgresql.JSON(astext_type=sa.Text()), nullable=True),
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('user_id', sa.Uuid(), nullable=False),
    sa.Column('created_at', sa.DateTime(), nullable=False),
    sa.ForeignKeyConstraint(['user_id'], ['user.id'], ),
    sa.PrimaryKeyConstraint('id')
    )

    # Create index for activitylog user_id
    op.create_index(op.f('ix_activitylog_user_id'), 'activitylog', ['user_id'], unique=False)
    op.create_index(op.f('ix_activitylog_created_at'), 'activitylog', ['created_at'], unique=False)


def downgrade() -> None:
    # Drop activitylog table
    op.drop_index(op.f('ix_activitylog_created_at'), table_name='activitylog')
    op.drop_index(op.f('ix_activitylog_user_id'), table_name='activitylog')
    op.drop_table('activitylog')

    # Remove columns from item table
    op.drop_column('item', 'updated_at')
    op.drop_column('item', 'created_at')
    op.drop_column('item', 'tags')
    op.drop_column('item', 'status')
    op.drop_column('item', 'priority')
    op.drop_column('item', 'category')

    # Revert item description length
    op.alter_column('item', 'description',
               existing_type=sa.VARCHAR(length=1000),
               type_=sa.VARCHAR(length=255),
               existing_nullable=True)

    # Remove columns from user table
    op.drop_column('user', 'notification_preferences')
    op.drop_column('user', 'language')
    op.drop_column('user', 'timezone')
    op.drop_column('user', 'profile_picture')
