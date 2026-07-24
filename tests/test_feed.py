from src.collector.werss_client import WeRSSClient
from src.parser.article_parser import ArticleParser

BASE_URL = "你的WeRSS地址"

ACCOUNT = "华日激光"

client = WeRSSClient(BASE_URL)

feed = client.fetch_feed(ACCOUNT)

article = ArticleParser.parse(
    feed.entries[0],
    source_id=1,
)

print(article.title)
print(article.url)
print(article.article_hash)
print(article.published_at)