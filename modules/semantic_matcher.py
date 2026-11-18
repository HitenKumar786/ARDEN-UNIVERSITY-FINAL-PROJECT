
from functools import lru_cache

from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

from config import MODEL_NAME
from modules.text_preprocessor import clean_text


@lru_cache(maxsize=1)
def load_model():
    """
    Load the Sentence-BERT model once
    and reuse it for subsequent requests.
    """
    return SentenceTransformer(MODEL_NAME)


def calculate_semantic_similarity(
    resume_text: str,
    job_description: str
) -> float:
    """
    Calculate semantic similarity between
    a resume and a job description.

    Returns cosine similarity in the range [-1, 1].
    """

    resume = clean_text(resume_text)
    job = clean_text(job_description)

    if not resume or not job:
        return 0.0

    model = load_model()

    embeddings = model.encode(
        [resume, job],
        convert_to_tensor=True,
        show_progress_bar=False
    )

    score = cos_sim(
        embeddings[0],
        embeddings[1]
    ).item()

    return float(max(-1.0, min(1.0, score)))


def calculate_semantic_percentage(
    resume_text: str,
    job_description: str
) -> float:
    """
    Convert positive cosine similarity to a
    0-100 display score.

    This is not a hiring probability.
    """
    similarity = calculate_semantic_similarity(
        resume_text,
        job_description
    )

    return round(max(0.0, similarity) * 100, 2)


def rank_jobs_semantically(
    resume_text: str,
    job_descriptions: list[dict]
) -> list[dict]:
    """
    Rank jobs using semantic similarity.
    """

    ranked_jobs = []

    for job in job_descriptions:
        score = calculate_semantic_percentage(
            resume_text,
            job["description"]
        )

        ranked_jobs.append({
            "title": job["title"],
            "description": job["description"],
            "semantic_percentage": score
        })

    return sorted(
        ranked_jobs,
        key=lambda job: job["semantic_percentage"],
        reverse=True
    )
