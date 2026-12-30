"""Central settings for Diagno. Change SCHOOL_NAME / TOPICS here."""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "models"
REPORT_DIR = BASE_DIR / "reports_out"
for _d in (DATA_DIR, MODEL_DIR, REPORT_DIR):
    _d.mkdir(exist_ok=True)

# SQLite by default (zero setup). For PostgreSQL set e.g.
# DATABASE_URL=postgresql+psycopg2://postgres:password@localhost/fyp_mathdb
PRODUCTION = os.getenv("DIAGNO_ENV", "").lower() == "production"
DISABLE_SHAP = os.getenv("DIAGNO_DISABLE_SHAP", "").lower() in ("1", "true", "yes")


def _db_url():
    url = os.getenv("DATABASE_URL", "")
    if url.startswith("postgres://"):
        url = "postgresql+psycopg2://" + url[len("postgres://"):]
    elif url.startswith("postgresql://"):
        url = "postgresql+psycopg2://" + url[len("postgresql://"):]
    return url or f"sqlite:///{BASE_DIR / 'diagno.db'}"


DATABASE_URL = _db_url()
_DEFAULT_SECRET = "change-this-secret-before-real-use"
SECRET_KEY = os.getenv("DIAGNO_SECRET", _DEFAULT_SECRET)
if PRODUCTION and (SECRET_KEY == _DEFAULT_SECRET or len(SECRET_KEY) < 24):
    raise RuntimeError("Production mode needs DIAGNO_SECRET set to a random value of at least 24 characters.")
TOKEN_HOURS = 8
SCHOOL_NAME = os.getenv("DIAGNO_SCHOOL", "SMK Damansara Damai")
# Who can create accounts: "approval" (default, admin approves), "open" (instant), or "closed"
REGISTRATION = os.getenv("DIAGNO_REGISTRATION", "approval").lower()

# code (used in CSV columns and as model features), full English name, short label for tables and charts.
# Malay names: Fungsi dan Persamaan Kuadratik, Asas Nombor, Penaakulan Logik, Operasi Set, Rangkaian dalam Teori Graf,
# Ketaksamaan Linear dalam Dua Pemboleh Ubah, Graf Gerakan, Sukatan Serakan Data Tak Terkumpul,
# Kebarangkalian Peristiwa Bergabung, Matematik Pengguna: Pengurusan Kewangan.
TOPICS = [
    ("kuadratik", "Quadratic Functions and Equations", "Quadratic"),
    ("asasnombor", "Number Bases", "Number bases"),
    ("logik", "Logical Reasoning", "Logic"),
    ("set", "Operations on Sets", "Sets"),
    ("rangkaian", "Network in Graph Theory", "Graph theory"),
    ("ketaksamaan", "Linear Inequalities in Two Variables", "Inequalities"),
    ("gerakan", "Graphs of Motion", "Motion graphs"),
    ("serakan", "Measures of Dispersion", "Dispersion"),
    ("kebarangkalian", "Probability of Combined Events", "Probability"),
    ("kewangan", "Consumer Mathematics: Financial Management", "Finance"),
]
TOPIC_CODES = [t[0] for t in TOPICS]
TOPIC_NAMES = {t[0]: t[1] for t in TOPICS}
TOPIC_SHORT = {t[0]: t[2] for t in TOPICS}
RISK_HIGH, RISK_MEDIUM = 5, 2  # number of weak topics for High / Medium risk (update the screen texts if you change these)
PASS_MARK = 50
