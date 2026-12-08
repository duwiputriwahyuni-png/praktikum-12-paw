"""Tabel kategori dan item untuk website UTS portofolio proyek.

Revision ID: 0003
Revises: 0002
"""

from alembic import op
import sqlalchemy as sa

revision = "0003"
down_revision = "0002"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "kategori",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nama", sa.String(length=60), nullable=False, unique=True),
    )
    op.create_table(
        "item",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("judul", sa.String(length=160), nullable=False),
        sa.Column(
            "kategori_id",
            sa.Integer(),
            sa.ForeignKey("kategori.id", ondelete="RESTRICT"),
            nullable=False,
        ),
        sa.Column("teknologi", sa.String(length=160), nullable=False),
        sa.Column("tahun", sa.Integer(), nullable=False),
        sa.Column("tautan", sa.Text(), nullable=True),
        sa.Column("deskripsi", sa.Text(), nullable=True),
        sa.CheckConstraint("tahun BETWEEN 2000 AND 2100"),
    )


def downgrade() -> None:
    op.drop_table("item")
    op.drop_table("kategori")
