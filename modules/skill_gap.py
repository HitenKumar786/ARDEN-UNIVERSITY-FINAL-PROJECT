
from modules.skill_extractor import extract_skills


def analyze_skill_gap(
    resume_text: str,
    job_description: str
) -> dict:
    """
    Compare extracted resume skills against
    extracted job-description skills.
    """

    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))

    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)
    additional = sorted(resume_skills - job_skills)

    if job_skills:
        coverage = round(
            len(matched) / len(job_skills) * 100, 2
        )
    else:
        coverage = 0.0

    return {
        "resume_skills": sorted(resume_skills),
        "job_skills": sorted(job_skills),
        "matched_skills": matched,
        "missing_skills": missing,
        "additional_skills": additional,
        "skill_coverage": coverage,
        "total_required_skills": len(job_skills),
        "total_matched_skills": len(matched)
    }
