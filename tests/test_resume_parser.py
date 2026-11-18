
import pytest

from modules.resume_parser import (
    extract_text,
    ResumeParseError
)


def test_txt_resume_extraction(tmp_path):

    resume = tmp_path / "resume.txt"

    resume.write_text(
        "Python SQL Machine Learning",
        encoding="utf-8"
    )

    result = extract_text(resume)

    assert "Python" in result
    assert "SQL" in result
    assert "Machine Learning" in result


def test_unsupported_file(tmp_path):

    resume = tmp_path / "resume.jpg"

    resume.write_text("test")

    with pytest.raises(ResumeParseError):

        extract_text(resume)


def test_missing_file():

    with pytest.raises(ResumeParseError):

        extract_text("missing_resume.pdf")
