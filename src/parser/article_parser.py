from __future__ import annotations

from email.utils import parsedate_to_datetime

from src.database.models import Article
from src.utils.hash_utils import generate_article_hash
from src.utils.text_utils import clean_html


class ArticleParser:
    """
    Parse one RSS entry into an Article object.
    """

    @staticmethod
    def parse(entry, source_id: str) -> Article:
        """
        Convert one RSS entry into an Article object.
        """

        # -------------------------
        # Title
        # -------------------------

        title = getattr(
            entry,
            "title",
            "",
        ).strip()

        # -------------------------
        # URL
        # -------------------------

        url = getattr(
            entry,
            "link",
            "",
        ).strip()

        # -------------------------
        # Author
        # -------------------------

        author = getattr(
            entry,
            "author",
            None,
        )

        # -------------------------
        # Content
        # -------------------------

        raw_content = ""

        if hasattr(entry, "summary"):
            raw_content = entry.summary

        content = clean_html(raw_content)

        # -------------------------
        # Publish Time
        # -------------------------

        publish_time = None

        if hasattr(entry, "published"):

            try:

                publish_time = parsedate_to_datetime(
                    entry.published
                )

            except Exception:

                publish_time = None

        # -------------------------
        # Hash
        # -------------------------

        article_hash = generate_article_hash(
            title,
            url,
        )

        # -------------------------
        # Build Article
        # -------------------------

        return Article(

            article_id="",

            source_id=source_id,

            title=title,

            content=content,

            author=author,

            url=url,

            publish_time=publish_time,

            language="zh",

            article_hash=article_hash,

            status="new",
        )