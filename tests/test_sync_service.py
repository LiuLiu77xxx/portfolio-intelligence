from src.services.sync_service import SyncService

service = SyncService(
    werss_base_url="http://123.56.118.195:8001/rss"
)

service.run()