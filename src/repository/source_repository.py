"""
Repository for Source table.
"""

from sqlalchemy import select

from src.database.connection import SessionLocal
from src.database.models import Source


class SourceRepository:
    """
    Database access layer for Source.
    """

    def __init__(self):
        self.session = SessionLocal()

    def get_all(self):
        """
        Return all configured sources.
        """

        stmt = (
            select(Source)
            .order_by(Source.source_id)
        )

        result = self.session.execute(stmt)

        return result.scalars().all()

    def get_by_type(self, source_type: str):
        """
        Return all sources of one type.
        """

        stmt = (
            select(Source)
            .where(Source.type == source_type)
            .order_by(Source.source_id)
        )

        result = self.session.execute(stmt)

        return result.scalars().all()

    def get_by_name(
        self,
        source_name: str,
    ):
        """
        Return one source by source name.
        """

        stmt = (
            select(Source)
            .where(Source.source_name == source_name)
        )

        result = self.session.execute(stmt)

        return result.scalar_one_or_none()

    def close(self):
        self.session.close()