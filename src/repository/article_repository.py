from sqlalchemy import select, func

from src.database.connection import SessionLocal
from src.database.models import Article


class ArticleRepository:
    """
    Repository for Article table.
    """

    def __init__(self):
        self.session = SessionLocal()
    
    def generate_article_id(self) -> str:
        """
        Generate next article ID.

        Example:

        A000001
        """

        count = self.session.query(
            func.count(Article.id)
        ).scalar()

        return f"A{count + 1:06d}"

    def save(
        self,
        article: Article,
    ) -> None:
        """
        Save one article.
        """

        article.article_id = self.generate_article_id()

        self.session.add(article)

        self.session.commit()

    def save_many(
        self,
        articles: list[Article],
    ) -> None:
        """
        Save multiple articles.
        """

        count = self.session.query(
            func.count(Article.id)
        ).scalar()

        for article in articles:

            count += 1

            article.article_id = f"A{count:06d}"

            self.session.add(article)

        self.session.commit()

    def exists(self, article_hash: str) -> bool:
        """
        Check whether an article already exists.
        """

        stmt = select(Article).where(
            Article.article_hash == article_hash
        )

        result = self.session.execute(stmt)

        return result.scalar_one_or_none() is not None

    def get_all(self) -> list[Article]:
        """
        Return all articles.
        """

        stmt = select(Article)

        result = self.session.execute(stmt)

        return list(result.scalars().all())

    def close(self):
        self.session.close()