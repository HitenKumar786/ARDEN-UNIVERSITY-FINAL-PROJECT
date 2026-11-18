
import pytest

from modules.text_preprocessor import clean_text, tokenize_text


def test_clean_text():
    text = "Python   SQL    Machine Learning"

    result = clean_text(text)

    assert result == "Python SQL Machine Learning"


def test_remove_email_and_url():
    text = "Contact me at test@example.com https://example.com"

    result = clean_text(text)

    assert "test@example.com" not in result
    assert "https://" not in result


def test_preserve_technical_terms():
    text = "C++ C# .NET Node.js"

    result = clean_text(text)

    assert "C++" in result
    assert "C#" in result
    assert ".NET" in result
    assert "Node.js" in result


def test_tokenize_text():
    text = "Python SQL Machine Learning"

    result = tokenize_text(text)

    assert result == ["python", "sql", "machine", "learning"]


def test_invalid_input():
    with pytest.raises(TypeError):
        clean_text(None)
