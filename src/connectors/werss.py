"""
Connector for communicating with WeRSS.
"""

from src.collector.werss_client import WeRSSClient


class WeRSSConnector:
    """
    High-level connector for WeRSS.
    """

    def __init__(self, base_url: str):
        self.client = WeRSSClient(base_url)

    def fetch_feed(self):
        """
        Fetch the FeedAll RSS.
        """

        return self.client.fetch_feed()