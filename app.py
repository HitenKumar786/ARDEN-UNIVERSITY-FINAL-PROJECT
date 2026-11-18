
from flask import (
    Flask,
    render_template,
    request
)

from werkzeug.utils import secure_filename
from pathlib import Path
from uuid import uuid4

from config import (
    UPLOAD_DIR,
    MAX_CONTENT_LENGTH,
    ALLOWED_EXTENSIONS
)

from modules.resume_parser import extract_text, ResumeParseError
from modules.explainability import generate_explanation


app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    error = None

    if request.method == "POST":

        resume_file = request.files.get("resume")
        job_description = request.form.get(
            "job_description", ""
        ).strip()

        if not resume_file or not resume_file.filename:
            error = "Please upload a resume."

        elif not job_description:
            error = "Please enter a job description."

        else:
            filename = secure_filename(
                resume_file.filename
            )

            extension = Path(filename).suffix.lower()

            if extension not in ALLOWED_EXTENSIONS:
                error = (
                    "Unsupported file format. "
                    "Please upload PDF, DOCX or TXT."
                )

            else:
                # Generate a unique temporary filename
                saved_path = (
                    UPLOAD_DIR /
                    f"{uuid4().hex}{extension}"
                )

                try:
                    resume_file.save(saved_path)

                    resume_text = extract_text(
                        str(saved_path)
                    )

                    result = generate_explanation(
                        resume_text,
                        job_description
                    )

                except ResumeParseError as exc:
                    error = str(exc)

                except Exception:
                    app.logger.exception(
                        "Resume analysis failed"
                    )
                    error = (
                        "Analysis failed. "
                        "Please try again."
                    )

                finally:
                    # Remove uploaded resume after analysis
                    saved_path.unlink(missing_ok=True)

    return render_template(
        "index.html",
        result=result,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
