from sqlalchemy import select

from src.database.connection import SessionLocal
from src.database.models import Company


class CompanyRepository:
    """
    Repository for Company table.
    """

    def __init__(self):
        self.session = SessionLocal()

    def get_by_company_id(
        self,
        company_id: str,
    ) -> Company | None:
        """
        Return one company by business ID.
        """

        stmt = select(Company).where(
            Company.company_id == company_id
        )

        result = self.session.execute(stmt)

        return result.scalar_one_or_none()

    def get_many(
        self,
        company_ids: list[str],
    ) -> list[Company]:
        """
        Return multiple companies.
        """

        companies = []

        for company_id in company_ids:

            company = self.get_by_company_id(
                company_id,
            )

            if company is not None:
                companies.append(company)

        return companies

    def close(self):
        self.session.close()