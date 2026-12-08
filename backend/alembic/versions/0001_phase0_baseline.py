"""phase0 baseline

Revision ID: 0001_phase0
Revises:
Create Date: 2026-03-26

Phase 0 establishes Alembic. Domain tables are added in Phase 1.
"""

from typing import Sequence, Union

revision: str = "0001_phase0"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
