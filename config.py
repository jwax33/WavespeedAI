from pathlib import Path

from dotenv import load_dotenv
import os

# Load .env automatically if present
load_dotenv()

APP_NAME = "WaveSpeed Studio"

PROJECT_ROOT = Path(__file__).parent

UPLOAD_FOLDER = PROJECT_ROOT / "uploads"
OUTPUT_FOLDER = PROJECT_ROOT / "outputs"

UPLOAD_FOLDER.mkdir(exist_ok=True)
OUTPUT_FOLDER.mkdir(exist_ok=True)

WAVESPEED_API_KEY = os.getenv("WAVESPEED_API_KEY", "")

BASE_URL = "https://api.wavespeed.ai/api/v3"

DEFAULT_MODEL = "wavespeed-ai/open-video"

POLL_INTERVAL = 2.0

REQUEST_TIMEOUT = 300