from src.database.models import Article
from src.repository.article_repository import ArticleRepository

repo = ArticleRepository()

article = Article(
    article_id="A000001",
    source_id="S001",
    title="Repository Test",
    content="Repository Test",
    url="https://example.com/test",
    article_hash="repository-test",
    language="zh",
)

if not repo.exists(article.article_hash):
    repo.save(article)

print(repo.get_all())

repo.close()