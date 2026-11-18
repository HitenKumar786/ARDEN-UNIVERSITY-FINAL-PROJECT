
from modules.skill_gap import analyze_skill_gap


def test_all_skills_matched():
    result = analyze_skill_gap(
        "Python SQL Docker",
        "Python SQL Docker"
    )

    assert result["skill_coverage"] == 100.0
    assert result["missing_skills"] == []


def test_partial_skill_match():
    result = analyze_skill_gap(
        "Python SQL Docker",
        "Python SQL AWS Docker"
    )

    assert result["skill_coverage"] == 75.0
    assert result["missing_skills"] == ["AWS"]


def test_no_skills_matched():
    result = analyze_skill_gap(
        "Python SQL",
        "Java Docker"
    )

    assert result["skill_coverage"] == 0.0
    assert len(result["missing_skills"]) == 2


def test_additional_skills():
    result = analyze_skill_gap(
        "Python SQL Docker",
        "Python SQL"
    )

    assert result["additional_skills"] == ["Docker"]


def test_empty_job_description():
    result = analyze_skill_gap(
        "Python SQL",
        ""
    )

    assert result["skill_coverage"] == 0.0
    assert result["total_required_skills"] == 0


def test_empty_resume():
    result = analyze_skill_gap(
        "",
        "Python SQL"
    )

    assert result["skill_coverage"] == 0.0
    assert result["missing_skills"] == ["Python", "SQL"]
