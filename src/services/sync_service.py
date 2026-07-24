"""
Synchronize articles from all configured sources.
"""

from urllib.parse import urljoin
from src.connectors.werss import WeRSSConnector
from src.repository.article_repository import ArticleRepository
from src.repository.source_repository import SourceRepository


class SyncService:
    """
    Orchestrates the synchronization pipeline.

    Collector
        ↓
    Parser
        ↓
    Repository
    """

    def __init__(self, werss_base_url: str):
        self.connector = WeRSSConnector(werss_base_url)
        self.article_repository = ArticleRepository()
        self.source_repository = SourceRepository()


    def run(self):
        """
        Entry point of one synchronization task.
        """

        print("=" * 50)
        print("Portfolio Intelligence Sync Started")
        print("=" * 50)

        # 下一步会继续实现
        print("Collector initialized.")
        print("Repository initialized.")

        sources = self.source_repository.get_all()

        print(f"Loaded {len(sources)} sources.")

        feed = self.connector.fetch_feed()

        print(
            f"Fetched {len(feed.entries)} entries."
        )

        for entry in feed.entries:

            print("-" * 50)

            print(entry.title)

            print(entry)

            print(entry.link)

            source = self.source_repository.get_by_name(
                entry.title,
            )

            if source is None:

               print("Not found in database.")

               continue

            print(
                f"Matched -> {source.source_id}"
            )

            mp_id = entry.link.split("/")[-1]

            rss_url = (
                f"http://123.56.118.195:8001/feed/{mp_id}.xml"
            )

            print(rss_url)

            articles = self.connector.client.fetch_articles(
                rss_url=rss_url,
                source_id=source.source_id,
            )

            print(
                f"Parsed {len(articles)} articles."
            )

            # 保存到数据库
            new_articles = []

            for article in articles:
                if not self.article_repository.exists(article.article_hash):
                    new_articles.append(article)

            if new_articles:
                self.article_repository.save_many(new_articles)
                print(f"Saved {len(new_articles)} new articles.")
            else:
                print("No new articles.")

        print("=" * 50)
        print("Sync Finished")
        print("=" * 50)

        self.article_repository.close()
        self.source_repository.close()