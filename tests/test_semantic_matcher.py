
import pytest
import torch

from unittest.mock import patch

from modules.semantic_matcher import (
    calculate_semantic_similarity,
    calculate_semantic_percentage,
    rank_jobs_semantically
)


class FakeModel:
    def encode(self, texts, **kwargs):
        vectors = {
            "Python SQL": [1.0, 0.0],
            "Python developer": [0.8, 0.6],
            "Cooking recipes": [0.0, 1.0]
        }

        return torch.tensor(
            [vectors[text] for text in texts],
            dtype=torch.float32
        )


@pytest.fixture
def mock_model():
    with patch(
        "modules.semantic_matcher.load_model",
        return_value=FakeModel()
    ):
        yield


def test_empty_resume():
    assert calculate_semantic_similarity(
        "", "Python developer"
    ) == 0.0


def test_identical_text(mock_model):
    score = calculate_semantic_similarity(
        "Python SQL", "Python SQL"
    )

    assert score == pytest.approx(1.0)


def test_related_text(mock_model):
    score = calculate_semantic_similarity(
        "Python SQL", "Python developer"
    )

    assert score == pytest.approx(0.8)


def test_unrelated_text(mock_model):
    score = calculate_semantic_similarity(
        "Python SQL", "Cooking recipes"
    )

    assert score == pytest.approx(0.0)


def test_semantic_percentage(mock_model):
    percentage = calculate_semantic_percentage(
        "Python SQL", "Python developer"
    )

    assert percentage == 80.0


def test_semantic_job_ranking(mock_model):
    jobs = [
        {
            "title": "Chef",
            "description": "Cooking recipes"
        },
        {
            "title": "Python Developer",
            "description": "Python developer"
        }
    ]

    ranked = rank_jobs_semantically(
        "Python SQL", jobs
    )

    assert ranked[0]["title"] == "Python Developer"
    assert ranked[0]["semantic_percentage"] == 80.0
