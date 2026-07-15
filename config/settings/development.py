from .base import *

DEBUG = True

# Database
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": env("DB_NAME"),
        "USER": env("DB_USER"),
        "PASSWORD": env("DB_PASSWORD"),
        "HOST": env("DB_HOST"),
        "PORT": env("DB_PORT", cast=int),
    }
}

MEDIA_ROOT = BASE_DIR / "media"

# Email (tampilkan di terminal saat development)
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# CSRF — domain/ip yang diizinkan kirim POST request
# Override di .env kalau butuh origin tambahan
CSRF_TRUSTED_ORIGINS = env(
    "CSRF_TRUSTED_ORIGINS",
    cast=Csv(),
    default="http://localhost,http://127.0.0.1",
)

# Django Debug Toolbar (opsional, install dulu: uv add --dev django-debug-toolbar)
# INSTALLED_APPS += ["debug_toolbar"]
# MIDDLEWARE += ["debug_toolbar.middleware.DebugToolbarMiddleware"]
# INTERNAL_IPS = ["127.0.0.1"]

# Logging
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "INFO"},
}
