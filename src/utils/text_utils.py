import re
from html import unescape

try:
    from bs4 import BeautifulSoup
except ImportError:
    BeautifulSoup = None


def clean_html(html: str | None) -> str:
    """
    Convert HTML content to clean plain text.

    Parameters
    ----------
    html : str | None
        Raw HTML string.

    Returns
    -------
    str
        Clean plain text.
    """

    if not html:
        return ""

    # HTML entities
    text = unescape(html)

    # Prefer BeautifulSoup if installed
    if BeautifulSoup is not None:
        soup = BeautifulSoup(text, "html.parser")
        text = soup.get_text(separator="\n")

    else:
        # Fallback using regex
        text = re.sub(r"<[^>]+>", "", text)

    # Remove extra blank lines
    text = re.sub(r"\n+", "\n", text)

    # Remove multiple spaces
    text = re.sub(r"[ \t]+", " ", text)

    return text.strip()