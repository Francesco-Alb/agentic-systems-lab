import re

from smolagents import tool


@tool
def count_words(text: str) -> int:
    """Count the number of words in a text.

    Args:
        text: The input text to analyse.
    """
    return len(text.split())


@tool
def get_text_statistics(text: str) -> dict[str, int]:
    """Calculate basic statistics for a text.

    Args:
        text: The input text to analyse.
    """
    words = text.split()
    sentences = re.findall(r"[.!?]+", text)

    return {
        "characters": len(text),
        "words": len(words),
        "sentences": len(sentences),
    }


@tool
def extract_keywords(text: str, min_length: int = 4) -> list[str]:
    """Extract unique words from a text, excluding short words.

    Args:
        text: The input text to analyse.
        min_length: Minimum number of characters for a keyword.
    """
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    return sorted({word for word in words if len(word) >= min_length})
