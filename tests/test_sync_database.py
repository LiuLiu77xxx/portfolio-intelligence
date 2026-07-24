from src.collector.werss_client import WeRSSClient
from src.parser.article_parser import ArticleParser
from src.repository.article_repository import ArticleRepository


RSS_URL = "http://123.56.118.195:8001/feed/all.rss"


client = WeRSSClient("")
repo = ArticleRepository()

feed = client.fetch_feed(RSS_URL)

saved = 0
skipped = 0

print("=" * 50)
print(f"Fetched {len(feed.entries)} entries")
print("=" * 50)

for entry in feed.entries:

    article = ArticleParser.parse(
        entry,
        source_id="S001",
    )

    if repo.exists(article.article_hash):

        skipped += 1

        print(f"Skipped: {article.title}")

        continue

    repo.save(article)

    saved += 1

    print(f"Saved: {article.article_id}")

print("=" * 50)
print(f"Saved   : {saved}")
print(f"Skipped : {skipped}")
print("=" * 50)

repo.close()