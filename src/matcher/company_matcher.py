from src.database.connection import SessionLocal
from src.database.models import Company


class CompanyMatcher:
    """
    Match an article to portfolio companies.
    """

    def __init__(self):

        session = SessionLocal()

        self.company_map = {}

        companies = session.query(
            Company
        ).all()

        for company in companies:

            keywords = set()

            keywords.add(
                company.company_name
            )

            keywords.add(
                company.short_name
            )

            self.company_map[
                company.company_id
            ] = keywords

        session.close()

    def match(
        self,
        text: str,
    ) -> list[str]:
        """
        Return matched company IDs.
        """

        matched = []

        for company_id, keywords in self.company_map.items():

            for keyword in keywords:

                if (
                    keyword
                    and keyword in text
                ):

                    matched.append(
                        company_id
                    )

                    break

        return matched