
import pytest

from modules.tfidf_matcher import (
    calculate_tfidf_similarity,
    calculate_match_percentage,
    rank_jobs
)


def test_identical_text():
    text = "Python SQL Machine Learning"

    score = calculate_tfidf_similarity(text, text)

    assert score == pytest.approx(1.0)


def test_unrelated_text():
    resume = "Python SQL Machine Learning"
    job = "Cooking baking restaurant hospitality"

    score = calculate_tfidf_similarity(resume, job)

    assert score == pytest.approx(0.0)


def test_empty_resume():
    score = calculate_tfidf_similarity(
        "",
        "Python developer required"
    )

    assert score == 0.0


def test_score_range():
    score = calculate_tfidf_similarity(
        "Python SQL Docker",
        "Python developer with Docker"
    )

    assert 0.0 <= score <= 1.0


def test_match_percentage():
    percentage = calculate_match_percentage(
        "Python SQL",
        "Python SQL"
    )

    assert percentage == 100.0


def test_rank_jobs():
    resume = "Python SQL Machine Learning"

    jobs = [
        {
            "title": "Chef",
            "description": "Cooking baking restaurant"
        },
        {
            "title": "Data Scientist",
            "description": "Python SQL Machine Learning"
        }
    ]

    ranked = rank_jobs(resume, jobs)

    assert ranked[0]["title"] == "Data Scientist"
    assert (
        ranked[0]["match_percentage"]
        >= ranked[1]["match_percentage"]
    )
