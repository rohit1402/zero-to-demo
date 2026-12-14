import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


def env(name: str, default: str = "") -> str:
    return os.getenv(name, default).strip()


DATABASE_PATH = ROOT / env("DATABASE_PATH", "data/app.db")
SEED_PATH = Path(env("SEED_PATH") or ROOT.parent / "contract" / "seed.sql")
CORS_ORIGINS = [o for o in env("CORS_ORIGINS", "http://localhost:5173").split(",") if o]
