from .base import *

# ==========================================
# PRODUCTION SETTINGS
# ==========================================
# Copy file ini ke production server, sesuaikan nilai di .env

DEBUG = False

ALLOWED_HOSTS = env("ALLOWED_HOSTS", cast=Csv())

# ==========================================
# DATABASE
# ==========================================

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": env("DB_NAME"),
        "USER": env("DB_USER"),
        "PASSWORD": env("DB_PASSWORD"),
        "HOST": env("DB_HOST"),
        "PORT": env("DB_PORT", cast=int),
        "CONN_MAX_AGE": 60,
    }
}

# ==========================================
# STATIC & MEDIA FILES
# ==========================================

# Folder untuk menyimpan file static hasil collectstatic
STATIC_ROOT = BASE_DIR / "staticfiles"

# Menambahkan hash pada nama file static mencegah cache browser
STORAGES = {
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage",
    },
}

MEDIA_ROOT = BASE_DIR / "media"

# ==========================================
# SECURITY HEADERS
# ==========================================

# Trusted origins untuk CSRF protection — isi dengan domain asli
# Contoh: ["https://example.com", "https://www.example.com"]
CSRF_TRUSTED_ORIGINS = env("CSRF_TRUSTED_ORIGINS", cast=Csv(), default="")

SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"

# HSTS — aktifkan setelah HTTPS berjalan benar
# SECURE_HSTS_SECONDS = 31536000   # 1 tahun
# SECURE_HSTS_INCLUDE_SUBDOMAINS = True
# SECURE_HSTS_PRELOAD = True

X_FRAME_OPTIONS = "DENY"
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Session
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SESSION_COOKIE_AGE = 259200  # 3 hari (default 2 minggu)
SESSION_SAVE_EVERY_REQUEST = True

# ==========================================
# EMAIL SMTP
# ==========================================

# Isi EMAIL_HOST, EMAIL_HOST_USER, EMAIL_HOST_PASSWORD di .env
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = env("EMAIL_HOST")
EMAIL_PORT = env("EMAIL_PORT", cast=int, default=587)
EMAIL_HOST_USER = env("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD")
EMAIL_USE_TLS = env("EMAIL_USE_TLS", cast=bool, default=True)

# ==========================================
# LOGGING
# ==========================================

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "[{asctime}] {levelname} {name}: {message}",
            "style": "{",
        }
    },
    "handlers": {
        "file": {
            "class": "logging.FileHandler",
            "filename": BASE_DIR / "logs/django.log",
            "formatter": "verbose",
        }
    },
    "root": {"handlers": ["file"], "level": "WARNING"},
}
