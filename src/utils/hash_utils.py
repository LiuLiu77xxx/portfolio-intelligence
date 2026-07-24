import hashlib


def generate_article_hash(
    title: str,
    url: str,
) -> str:
    """
    Generate a unique hash for an article.
    """

    text = f"{title}|{url}"

    return hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest()