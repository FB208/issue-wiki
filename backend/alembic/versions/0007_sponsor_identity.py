"""add sponsor identity

Revision ID: 0007_sponsor_identity
Revises: 0006_site_settings
Create Date: 2026-08-27
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0007_sponsor_identity"
down_revision: str | None = "0006_site_settings"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("sponsor_orders", sa.Column("sponsor_name", sa.String(length=80), nullable=True))
    op.add_column("sponsor_orders", sa.Column("contact_email", sa.String(length=255), nullable=True))
    op.create_index(op.f("ix_sponsor_orders_contact_email"), "sponsor_orders", ["contact_email"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_sponsor_orders_contact_email"), table_name="sponsor_orders")
    op.drop_column("sponsor_orders", "contact_email")
    op.drop_column("sponsor_orders", "sponsor_name")
