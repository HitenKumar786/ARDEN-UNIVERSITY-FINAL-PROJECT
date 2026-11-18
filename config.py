
from pathlib import Path

# Main project directory
BASE_DIR = Path(__file__).resolve().parent

# Resume upload directory
UPLOAD_DIR = BASE_DIR / "uploads"

# Maximum upload size: 10 MB
MAX_CONTENT_LENGTH = 10 * 1024 * 1024

# Supported resume formats
ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt"
}

# Sentence-BERT model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"