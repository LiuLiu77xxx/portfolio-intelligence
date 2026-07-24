from src.collector.werss_client import WeRSSClient
from src.parser.article_parser import ArticleParser

RSS_URL = "http://123.56.118.195:8001/feed/all.rss"

client = WeRSSClient("")

feed = client.fetch_feed(RSS_URL)

print(f"Feed title: {feed.feed.title}")
print(f"Entries: {len(feed.entries)}")

entry = feed.entries[0]

article = ArticleParser.parse(
    entry,
    source_id="S001",
)

print("-" * 50)
print(article.title)
print(article.author)
print(article.url)
print(article.publish_time)
print(article.article_hash)
print(article.content[:300])