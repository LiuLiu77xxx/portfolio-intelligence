from src.matcher.company_matcher import CompanyMatcher
from src.repository.company_repository import CompanyRepository
from src.database.models import Article


class ArticleService:
    """
    Process one article.
    """

    def __init__(self):

        self.matcher = CompanyMatcher()

        self.company_repository = CompanyRepository()

    def match_companies(
        self,
        article,
    ):
        """
        Match companies for one article.
        """

        text = " ".join(
            filter(
                None,
                [
                    article.title,
                    article.content,
                ],
            )
        )

        return self.matcher.match(text)
    
    def attach_companies(
        self,
        article: Article,
):
        """
        Attach matched companies to one article.
        """

        company_ids = self.match_companies(
        article,
        )

        companies = self.company_repository.get_many(
        company_ids,
        )

        article.companies.extend(
        companies,
        )

        return article