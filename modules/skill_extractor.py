
import re

from modules.text_preprocessor import clean_text


# Technical skill taxonomy
SKILL_CATEGORIES = {
    "Programming": [
        "Python", "Java", "JavaScript", "TypeScript",
        "C++", "C#", "R", "SQL", "Scala", "Go"
    ],
    "AI and Machine Learning": [
        "Machine Learning", "Deep Learning",
        "Natural Language Processing", "NLP",
        "Computer Vision", "TensorFlow", "PyTorch",
        "Scikit-learn", "Keras", "Transformers"
    ],
    "Data Engineering": [
        "Pandas", "NumPy", "Apache Spark",
        "Hadoop", "Airflow", "ETL", "Kafka"
    ],
    "Databases": [
        "PostgreSQL", "MySQL", "MongoDB",
        "Redis", "SQLite"
    ],
    "Cloud and DevOps": [
        "AWS", "Azure", "Google Cloud", "GCP",
        "Docker", "Kubernetes", "Git", "Linux",
        "CI/CD"
    ],
    "Analytics": [
        "Power BI", "Tableau", "Excel",
        "Statistics", "Data Visualization"
    ]
}


def extract_skills(text: str) -> list[str]:
    """
    Extract technical skills from resume or job text.

    Uses case-insensitive matching with boundaries
    to avoid partial-word false positives.
    """

    cleaned_text = clean_text(text)

    detected_skills = []

    for skills in SKILL_CATEGORIES.values():
        for skill in skills:

            pattern = (
                r"(?<!\w)"
                + re.escape(skill)
                + r"(?!\w)"
            )

            if re.search(
                pattern,
                cleaned_text,
                flags=re.IGNORECASE
            ):
                detected_skills.append(skill)

    return sorted(set(detected_skills), key=str.lower)


def categorize_skills(skills: list[str]) -> dict:
    """
    Group extracted skills by category.
    """

    categorized = {}

    for category, known_skills in SKILL_CATEGORIES.items():

        matches = [
            skill for skill in skills
            if skill in known_skills
        ]

        if matches:
            categorized[category] = matches

    return categorized
