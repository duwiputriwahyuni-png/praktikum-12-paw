"""Tambah kolom deskripsi ke tabel matkul.

Revision ID: 0002
Revises: 0001
"""

from alembic import op
import sqlalchemy as sa

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Berkas migrasi ini dibaca dulu sebelum upgrade: isinya hanya
    # menambah satu kolom deskripsi yang boleh kosong.
    op.add_column("matkul", sa.Column("deskripsi", sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column("matkul", "deskripsi")
