from sqlalchemy import desc

from src.database.connection import SessionLocal
from src.database.models import (
    Company,
    Source,
    Article,
)

session = SessionLocal()

# =====================================
# Summary
# =====================================

companies = session.query(Company).count()
sources = session.query(Source).count()
articles = session.query(Article).count()

print("=" * 50)
print("Portfolio Intelligence Database")
print("=" * 50)

print(f"Companies : {companies}")
print(f"Sources   : {sources}")
print(f"Articles  : {articles}")

print("=" * 50)

# =====================================
# Latest Articles
# =====================================

latest_articles = (
    session.query(Article)
    .order_by(desc(Article.id))
    .limit(10)
    .all()
)

if latest_articles:

    print("\nLatest Articles\n")

    for article in latest_articles:

        print("-" * 50)

        print(f"ID      : {article.article_id}")
        print(f"Title   : {article.title}")
        print(f"Source  : {article.source_id}")
        print(f"Publish : {article.publish_time}")

else:

    print("No articles found.")

session.close()