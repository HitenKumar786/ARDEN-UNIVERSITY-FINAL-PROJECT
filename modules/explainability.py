
from modules.tfidf_matcher import calculate_match_percentage
from modules.semantic_matcher import calculate_semantic_percentage
from modules.skill_gap import analyze_skill_gap


def generate_explanation(
    resume_text: str,
    job_description: str
) -> dict:
    """
    Generate an explainable resume-job comparison.

    Combines:
    - TF-IDF similarity
    - Sentence-BERT similarity
    - Rule-based skill gap analysis

    Scores are descriptive, not hiring probabilities.
    """

    tfidf_score = calculate_match_percentage(
        resume_text,
        job_description
    )

    semantic_score = calculate_semantic_percentage(
        resume_text,
        job_description
    )

    skill_analysis = analyze_skill_gap(
        resume_text,
        job_description
    )

    matched = skill_analysis["matched_skills"]
    missing = skill_analysis["missing_skills"]
    additional = skill_analysis["additional_skills"]
    coverage = skill_analysis["skill_coverage"]
    total_required = skill_analysis["total_required_skills"]

    explanation_parts = []

    if total_required == 0:
        explanation_parts.append(
            "No technical job requirements were detected "
            "in the current skill taxonomy. "
            "Skill coverage cannot be meaningfully assessed."
        )
    else:
        explanation_parts.append(
            f"The resume contains {len(matched)} of "
            f"{total_required} detected job-required skills "
            f"({coverage:.2f}% coverage)."
        )

    if matched:
        explanation_parts.append(
            "Matched skills: " + ", ".join(matched) + "."
        )

    if missing:
        explanation_parts.append(
            "Skills not detected in the resume: "
            + ", ".join(missing) + "."
        )

    if additional:
        explanation_parts.append(
            "Additional resume skills: "
            + ", ".join(additional) + "."
        )

    explanation_parts.append(
        f"TF-IDF lexical similarity is {tfidf_score:.2f}%, "
        f"while Sentence-BERT semantic similarity is "
        f"{semantic_score:.2f}%."
    )

    explanation_parts.append(
        "These results describe textual similarity and "
        "detected skill overlap. They do not establish "
        "candidate suitability or predict hiring outcomes."
    )

    return {
        "tfidf_similarity": tfidf_score,
        "semantic_similarity": semantic_score,
        "skill_coverage": coverage,
        "matched_skills": matched,
        "missing_skills": missing,
        "additional_skills": additional,
        "explanation": " ".join(explanation_parts)
    }
