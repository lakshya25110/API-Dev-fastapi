"""add foreign key to posts

Revision ID: 446a82d138ab
Revises: 65c4322914f3
Create Date: 2026-12-06 09:22:14.837855

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '446a82d138ab'
down_revision: Union[str, Sequence[str], None] = '65c4322914f3'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('owner_id', sa.Integer(), nullable=False))
    op.create_foreign_key(None, 'posts', 'users', ['owner_id'], ['id'], ondelete='CASCADE')
    
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint(None, 'posts', type_='foreignkey')
    op.drop_column('posts', 'owner_id')
   
    pass
