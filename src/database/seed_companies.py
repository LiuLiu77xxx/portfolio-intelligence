from pathlib import Path

import pandas as pd

from src.database.connection import SessionLocal
from src.database.models import Company

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = PROJECT_ROOT / "config" / "companies.csv"


def main():
    df = pd.read_csv(CSV_PATH)

    session = SessionLocal()

    created = 0
    updated = 0

    for _, row in df.iterrows():

        company = session.query(Company).filter_by(
            company_id=row["company_id"]
        ).first()

        if company is None:
            company = Company(
                company_id=row["company_id"]
            )
            session.add(company)
            created += 1
        else:
            updated += 1

        company.company_name = row["company_name"]
        company.short_name = row["short_name"]

        company.aliases = (
            row["aliases"]
            if pd.notna(row["aliases"])
            else None
        )

        company.industry = (
            row["industry"]
            if pd.notna(row["industry"])
            else None
        )

        company.official_wechat = (
            row["official_wechat"]
            if pd.notna(row["official_wechat"])
            else None
        )

        company.website = (
            row["website"]
            if pd.notna(row["website"])
            else None
        )

        company.status = (
            row["status"]
            if pd.notna(row["status"])
            else None
        )

        company.notes = (
            row["notes"]
            if pd.notna(row["notes"])
            else None
        )

        company.invested = (
            str(row["invested"]).strip().upper() == "Y"
        )

    session.commit()

    print("===================================")
    print(f"Created : {created}")
    print(f"Updated : {updated}")
    print(f"Total    : {len(df)}")
    print("===================================")


if __name__ == "__main__":
    main()