import requests
import feedparser

from src.parser.article_parser import ArticleParser


class WeRSSClient:
    """
    Client for fetching RSS feeds from WeRSS.
    """

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def build_feed_url(self, account: str) -> str:
        """
        Build RSS URL from a WeRSS account name.
        """

        return f"{self.base_url}/{account}"

    def fetch_feed(self):
        """
        Fetch FeedAll RSS.
        """

        response = requests.get(
            self.base_url,
            timeout=30,
        )

        response.raise_for_status()

        return feedparser.parse(
            response.text,
       )

    def fetch_articles(
        self,
        rss_url: str,
        source_id: str,
    ):
        """
        Fetch one RSS feed and parse all articles.
        """

        response = requests.get(
            rss_url,
            timeout=30,
        )

        response.raise_for_status()

        print("=" * 80)
        print(response.url)
        print(response.text[:1000])

        feed = feedparser.parse(
            response.text,
        )

        articles = []

        for entry in feed.entries:

            article = ArticleParser.parse(
                entry,
                source_id=source_id,
            )

            articles.append(article)

        return articles