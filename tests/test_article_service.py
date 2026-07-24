from src.database.models import Article
from src.services.article_service import ArticleService

service = ArticleService()

article = Article(
    article_id="A999999",
    source_id="S001",
    title="华日激光与墨睿科技达成合作。",
    content="双方将在激光领域展开合作。",
    url="https://test.com",
    article_hash="test",
)

service.attach_companies(
    article,
)

print(article.companies)