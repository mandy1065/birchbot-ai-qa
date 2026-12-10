import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")
# A pasted key often carries a hidden newline or space, which breaks the HTTP header.
if os.getenv("OPENAI_API_KEY"):
    os.environ["OPENAI_API_KEY"] = os.environ["OPENAI_API_KEY"].strip()

MODEL = os.getenv("BIRCHBOT_MODEL", "gpt-4o-mini")
EMBED_MODEL = os.getenv("BIRCHBOT_EMBED_MODEL", "text-embedding-3-small")
TEMPERATURE = float(os.getenv("BIRCHBOT_TEMPERATURE", "0.2"))
TOP_K = int(os.getenv("BIRCHBOT_TOP_K", "3"))
PROMPT_VERSION = os.getenv("BIRCHBOT_PROMPT", "system_v1")
FACT_DIR = ROOT / "data" / "fact_sheets"
INDEX_FILE = ROOT / "data" / "index.json"
