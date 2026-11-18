
from unittest.mock import patch

from modules.explainability import generate_explanation


def test_explanation_with_missing_skills():
    with patch(
        "modules.explainability.calculate_match_percentage",
        return_value=60.0
    ), patch(
        "modules.explainability.calculate_semantic_percentage",
        return_value=75.0
    ):

        result = generate_explanation(
            "Python SQL",
            "Python SQL Docker"
        )

    assert result["tfidf_similarity"] == 60.0
    assert result["semantic_similarity"] == 75.0
    assert result["skill_coverage"] == 66.67
    assert result["missing_skills"] == ["Docker"]
    assert "Docker" in result["explanation"]


def test_all_skills_matched():
    with patch(
        "modules.explainability.calculate_match_percentage",
        return_value=100.0
    ), patch(
        "modules.explainability.calculate_semantic_percentage",
        return_value=100.0
    ):

        result = generate_explanation(
            "Python SQL Docker",
            "Python SQL Docker"
        )

    assert result["skill_coverage"] == 100.0
    assert result["missing_skills"] == []


def test_no_detected_job_skills():
    with patch(
        "modules.explainability.calculate_match_percentage",
        return_value=0.0
    ), patch(
        "modules.explainability.calculate_semantic_percentage",
        return_value=0.0
    ):

        result = generate_explanation(
            "Python SQL",
            "Excellent communication and teamwork"
        )

    assert result["skill_coverage"] == 0.0
    assert "cannot be meaningfully assessed" in result["explanation"]


def test_additional_skills():
    with patch(
        "modules.explainability.calculate_match_percentage",
        return_value=50.0
    ), patch(
        "modules.explainability.calculate_semantic_percentage",
        return_value=70.0
    ):

        result = generate_explanation(
            "Python SQL Docker",
            "Python SQL"
        )

    assert result["additional_skills"] == ["Docker"]
    assert "Additional resume skills" in result["explanation"]
