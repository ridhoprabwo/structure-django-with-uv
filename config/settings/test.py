from .base import *

# Testing biasanya pakai SQLite agar cepat
DATABASES = {
    "default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}
}
