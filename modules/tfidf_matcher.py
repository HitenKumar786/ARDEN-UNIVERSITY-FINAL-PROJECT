
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from modules.text_preprocessor import clean_text


def calculate_tfidf_similarity(
    resume_text: str,
    job_description: str
) -> float:
    """
    Calculate TF-IDF cosine similarity
    between a resume and job description.
    """

    resume = clean_text(resume_text)
    job = clean_text(job_description)

    if not resume or not job:
        return 0.0

    vectorizer = TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),
        stop_words="english"
    )

    try:
        tfidf_matrix = vectorizer.fit_transform(
            [resume, job]
        )
    except ValueError:
        # Handles documents containing only stop words.
        return 0.0

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return float(max(0.0, min(1.0, similarity)))


def calculate_match_percentage(
    resume_text: str,
    job_description: str
) -> float:
    """
    Convert cosine similarity into a percentage.
    This is not a hiring probability.
    """

    similarity = calculate_tfidf_similarity(
        resume_text,
        job_description
    )

    return round(similarity * 100, 2)


def rank_jobs(
    resume_text: str,
    job_descriptions: list[dict]
) -> list[dict]:
    """
    Rank jobs by TF-IDF similarity.
    """

    ranked_jobs = []

    for job in job_descriptions:
        score = calculate_match_percentage(
            resume_text,
            job["description"]
        )

        ranked_jobs.append({
            "title": job["title"],
            "description": job["description"],
            "match_percentage": score
        })

    return sorted(
        ranked_jobs,
        key=lambda job: job["match_percentage"],
        reverse=True
    )
