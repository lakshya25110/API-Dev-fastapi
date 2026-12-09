""" add new column to post table

Revision ID: ce49c8aa7f1b
Revises: d0e1ffa4aae2
Create Date: 2026-12-06 09:01:35.835162

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ce49c8aa7f1b'
down_revision: Union[str, Sequence[str], None] = 'd0e1ffa4aae2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
