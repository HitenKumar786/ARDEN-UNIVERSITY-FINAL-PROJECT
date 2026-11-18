
import re


def clean_text(text: str) -> str:
    """
    Clean and normalize resume or job-description text.

    Preserves technical terms such as:
    Python, C++, C#, .NET, Node.js and SQL.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    # Normalize whitespace
    text = text.replace("\r", "\n")
    text = re.sub(r"\s+", " ", text)

    # Remove email addresses
    text = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        " ",
        text
    )

    # Remove URLs
    text = re.sub(
        r"https?://\S+|www\.\S+",
        " ",
        text,
        flags=re.IGNORECASE
    )

    # Remove phone numbers
    text = re.sub(
        r"\+?\d[\d\s().-]{7,}\d",
        " ",
        text
    )

    # Normalize common technical terms
    replacements = {
        "c plus plus": "c++",
        "c sharp": "c#",
        "dot net": ".net",
        "node js": "node.js"
    }

    for old, new in replacements.items():
        text = re.sub(
            r"\b" + re.escape(old) + r"\b",
            new,
            text,
            flags=re.IGNORECASE
        )

    # Remove unwanted punctuation while preserving
    # technical characters: + # . -
    text = re.sub(
        r"[^a-zA-Z0-9+#.\- ]",
        " ",
        text
    )

    # Normalize repeated spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def tokenize_text(text: str) -> list:
    """
    Convert cleaned text into lowercase tokens.
    """

    cleaned = clean_text(text)

    return [
        token.lower()
        for token in cleaned.split()
        if token.strip()
    ]
