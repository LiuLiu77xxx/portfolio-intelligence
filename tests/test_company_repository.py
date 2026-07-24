from src.repository.company_repository import CompanyRepository

repo = CompanyRepository()

company = repo.get_by_company_id("C001")

print(company)

companies = repo.get_many(
    [
        "C001",
        "C013",
    ]
)

print(companies)

repo.close()