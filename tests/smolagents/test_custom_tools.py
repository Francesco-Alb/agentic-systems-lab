from agentic_systems_lab.smolagents.custom_tools import (
    count_words,
    extract_keywords,
    get_text_statistics,
)


def test_count_words() -> None:
    assert count_words("Natural language processing is interesting.") == 5
    assert count_words("") == 0


def test_get_text_statistics() -> None:
    result = get_text_statistics("Hello world. This is a test!")

    assert result == {
        "characters": 28,
        "words": 6,
        "sentences": 2,
    }


def test_extract_keywords() -> None:
    result = extract_keywords("Python python NLP research analysis")

    assert result == ["analysis", "python", "research"]


def test_extract_keywords_custom_min_length() -> None:
    result = extract_keywords("Python NLP AI", min_length=2)

    assert result == ["ai", "nlp", "python"]
