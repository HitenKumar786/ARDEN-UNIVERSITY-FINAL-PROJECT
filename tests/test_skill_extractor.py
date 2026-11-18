
from modules.skill_extractor import (
    extract_skills,
    categorize_skills
)


def test_extract_programming_skills():
    text = "Experienced with Python, SQL and Java."

    result = extract_skills(text)

    assert "Python" in result
    assert "SQL" in result
    assert "Java" in result


def test_extract_ai_skills():
    text = "Machine Learning with TensorFlow and PyTorch."

    result = extract_skills(text)

    assert "Machine Learning" in result
    assert "TensorFlow" in result
    assert "PyTorch" in result


def test_no_false_partial_match():
    text = "I enjoy traveling and gardening."

    result = extract_skills(text)

    assert "R" not in result
    assert "Go" not in result


def test_case_insensitive():
    text = "python and docker"

    result = extract_skills(text)

    assert "Python" in result
    assert "Docker" in result


def test_categorize_skills():
    skills = ["Python", "SQL", "Docker"]

    result = categorize_skills(skills)

    assert "Programming" in result
    assert "Cloud and DevOps" in result
    assert "Docker" in result["Cloud and DevOps"]


def test_empty_text():
    assert extract_skills("") == []
