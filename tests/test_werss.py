from src.collector.werss_client import WeRSSClient

client = WeRSSClient(
    "http://123.56.118.195:8001"
)

feed = client.fetch_feed("华日激光")

print(feed.feed.title)

print("=" * 50)

for entry in feed.entries[:5]:
    print(entry.title)