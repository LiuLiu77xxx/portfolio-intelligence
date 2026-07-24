from src.collector.werss_client import WeRSSClient

RSS_URL = "http://123.56.118.195:8001/feed/all.rss"

client = WeRSSClient("")

feed = client.fetch_feed(RSS_URL)

entry = feed.entries[0]

print(entry.keys())