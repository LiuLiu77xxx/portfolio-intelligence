from src.matcher.company_matcher import CompanyMatcher

matcher = CompanyMatcher()

text = """
华日激光与墨睿科技签署合作协议。
"""

result = matcher.match(text)

print(result)