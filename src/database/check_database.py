from src.database.connection import SessionLocal
from src.database.models import Company

session = SessionLocal()

companies = session.query(Company).all()

print(f"共有 {len(companies)} 家企业\n")

for company in companies:
    print(
        f"{company.company_id} | "
        f"{company.short_name} | "
        f"{company.industry}"
    )