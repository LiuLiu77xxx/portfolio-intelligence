from pathlib import Path

import pandas as pd

from src.database.connection import SessionLocal
from src.database.models import Source

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = PROJECT_ROOT / "config" / "sources.csv"


def main():
    df = pd.read_csv(CSV_PATH)

    session = SessionLocal()

    created = 0
    updated = 0

    for _, row in df.iterrows():

        source = (
            session.query(Source)
            .filter_by(source_id=row["source_id"])
            .first()
        )

        if source is None:
            source = Source(
                source_id=row["source_id"]
            )
            session.add(source)
            created += 1
        else:
            updated += 1

        source.source_name = row["source_name"]
        source.category = row["category"]

        source.company_id = (
            row["company_id"]
            if pd.notna(row["company_id"])
            else None
        )

        source.rss_url = (
            row["rss_url"]
            if pd.notna(row["rss_url"])
            else None
        )

        source.enabled = (
            str(row["enabled"]).upper() == "Y"
        )

        source.priority = int(row["priority"])

        source.notes = (
            row["notes"]
            if pd.notna(row["notes"])
            else None
        )

    session.commit()

    print("=" * 35)
    print(f"Created : {created}")
    print(f"Updated : {updated}")
    print(f"Total    : {len(df)}")
    print("=" * 35)

    session.close()


if __name__ == "__main__":
    main()