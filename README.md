# Panduan Memulai Project Django Modern dengan UV

> Panduan ini menjelaskan langkah-langkah memulai project Django menggunakan UV sebagai package manager, mengikuti best practice yang umum digunakan di dunia industri.

---

## Daftar Isi

1. [Install UV](#1-install-uv)
2. [Membuat Folder Project](#2-membuat-folder-project)
3. [Inisialisasi Project UV](#3-inisialisasi-project-uv)
4. [Membuat Virtual Environment](#4-membuat-virtual-environment)
5. [Mengaktifkan Virtual Environment](#5-mengaktifkan-virtual-environment)
6. [Setup .gitignore](#6-setup-gitignore)
7. [Menginstall Django dan Dependency Awal](#7-menginstall-django-dan-dependency-awal)
8. [Membuat Project Django](#8-membuat-project-django)
9. [Membangun Struktur Folder](#9-membangun-struktur-folder)
10. [Membuat App Django](#10-membuat-app-django)
11. [Konfigurasi Awal Django](#11-konfigurasi-awal-django)
12. [Custom User Model](#12-custom-user-model--wajib-sebelum-migrasi-pertama)
13. [Migrasi Database Pertama](#13-migrasi-database-pertama)
14. [Verifikasi Project](#14-verifikasi-project)
15. [Mengelola Dependency](#15-mengelola-dependency)

---

## 1. Install UV

UV digunakan untuk mengelola virtual environment dan dependency Python dengan lebih cepat dibandingkan `pip` biasa.

**Linux / macOS:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Verifikasi instalasi:**
```bash
uv --version
```

---

## 2. Membuat Folder Project

```bash
mkdir django_project
cd django_project
```

---

## 3. Inisialisasi Project UV

```bash
uv init
```

Perintah ini akan menghasilkan:

```
pyproject.toml
README.md
main.py        ← hapus, tidak digunakan di Django
```

Hapus `main.py`:
```bash
rm main.py
```

---

## 4. Membuat Virtual Environment

```bash
uv venv
```

Perintah ini membuat folder `.venv/` yang menyimpan seluruh dependency project secara terisolasi.

> **Catatan:** UV otomatis mendeteksi versi Python. Untuk menentukan versi eksplisit, gunakan `uv venv --python 3.12`.

### Mengaktifkan Virtual Environment

**Linux / macOS:**
```bash
source .venv/bin/activate
```

**Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

Jika berhasil, `(.venv)` akan muncul di awal baris terminal.

---

## 5. Setup `.gitignore`

> **Penting:** Buat `.gitignore` sebelum `git init` atau commit pertama.

Buat file `.gitignore` di root project:

```text
# PYTHON & ENVIRONMENT
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# UV & Virtual Environment
.venv/
env/
venv/
ENV/

# Catatan: File 'uv.lock' JANGAN dimasukkan ke .gitignore.
# File uv.lock WAJIB di-commit agar versi dependency konsisten.

# DJANGO
.env
.env.production
.env.local

# Database lokal
db.sqlite3
db.sqlite3-journal

# Media dan Static (Hasil collectstatic)
/media/
/staticfiles/

# LOGS & CACHE
/logs/
*.log
.celery/
celerybeat-schedule
celerybeat.pid

# Pytest & Coverage
.pytest_cache/
.coverage
htmlcov/
.tox/

# Ruff / Linter Caches
.ruff_cache/

# IDE & OS FILES
.idea/
.vscode/
*.swp
.DS_Store
Thumbs.db
```

---

## 6. Menginstall Django dan Dependency Awal

```bash
uv add django
uv add python-decouple
uv add --group dev psycopg2-binary   # Development
uv add --group prod psycopg2         # Production
```

Keterangan:
- `python-decouple` — membaca konfigurasi dari file `.env`
- `psycopg2-binary` — untuk development lokal
- `psycopg2` — untuk production (dikompilasi dari source, lebih stabil)

---

## 7. Membuat Project Django

```bash
uv run django-admin startproject config .
```

Tanda titik (`.`) memastikan file project dibuat langsung di folder aktif.

Struktur awal project:

```
django_project/
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── .venv/
├── .gitignore
├── manage.py
├── pyproject.toml
└── uv.lock
```

---

## 8. Membangun Struktur Folder

### Pindahkan File Konfigurasi ke `config/settings/`

```bash
mkdir -p config/settings
touch config/settings/__init__.py
mv config/settings.py config/settings/base.py
```

Buat file per environment:
```bash
touch config/settings/development.py
touch config/settings/production.py
touch config/settings/test.py
```

### Ubah `config/urls.py` menjadi Package

```bash
mkdir config/urls
mv config/urls.py config/urls/__init__.py
touch config/urls/web.py
touch config/urls/api.py
```

### Buat Folder `apps` dan Folder Pendukung

```bash
mkdir apps common infrastructure scripts static templates
touch apps/__init__.py common/__init__.py infrastructure/__init__.py
mkdir templates/errors
touch templates/errors/404.html templates/errors/500.html templates/errors/403.html
touch static/.gitkeep
```

> **Catatan:** Folder `docs/`, `logs/`, `media/` bisa dibuat nanti sesuai kebutuhan.

### Struktur Akhir Project

```
django_project/
├── apps/
│   ├── __init__.py
│   ├── core/          (akan dibuat)
│   └── users/         (akan dibuat)
├── common/
│   ├── __init__.py
│   ├── exceptions.py
│   ├── mixins.py
│   ├── pagination.py
│   └── permissions.py
├── config/
│   ├── __init__.py
│   ├── urls/
│   │   ├── __init__.py    ← ROOT_URLCONF
│   │   ├── web.py         ← Routing halaman web
│   │   └── api.py         ← Routing endpoint API
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── production.py
│   │   └── test.py
│   ├── wsgi.py
│   └── asgi.py
├── infrastructure/
│   ├── email/
│   ├── storage/
│   └── payment/
├── scripts/
├── static/
│   └── .gitkeep
├── templates/
│   └── errors/
│       ├── 404.html
│       ├── 500.html
│       └── 403.html
├── .env
├── .env.example
├── .gitignore
├── .python-version
├── manage.py
├── pyproject.toml
├── README.md
└── uv.lock
```

---

## 9. Membuat App Django

### App `users`

```bash
uv run manage.py startapp users apps/users
```

### App `core`

App `core` berfungsi sebagai app inti untuk base models, custom error handlers, dan utility yang membutuhkan model/migration.

```bash
uv run manage.py startapp core apps/core
```

### Struktur Tambahan di `apps/users/`

```bash
mkdir apps/users/urls apps/users/tests apps/users/management apps/users/management/commands
touch apps/users/urls/__init__.py apps/users/urls/web.py apps/users/urls/api.py
touch apps/users/tests/__init__.py
touch apps/users/management/__init__.py apps/users/management/commands/__init__.py
touch apps/users/selectors.py apps/users/serializers.py apps/users/services.py
```

### Ubah `apps/users/apps.py`

```python
from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.users"
    label = "users"
    verbose_name = "Authentication and Authorization"
```

### Ubah `apps/core/apps.py`

```python
from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.core"
```

---

## 10. Konfigurasi Awal Django

### Membuat File `.env` dan `.env.example`

```bash
touch .env .env.example
```

Isi `.env` (dan salin ke `.env.example` tanpa nilai sensitif):

```text
# CORE DJANGO SETTINGS
SETTINGS_MODULE=config.settings.development
SECRET_KEY=ganti_dengan_secret_key_yang_panjang_dan_acak
ALLOWED_HOSTS=127.0.0.1,localhost

# DATABASE (PostgreSQL)
DB_NAME=nama_database_anda
DB_USER=user_database_anda
DB_PASSWORD=password_database_anda
DB_HOST=127.0.0.1
DB_PORT=5432

# EMAIL SMTP
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=email_anda@gmail.com
EMAIL_HOST_PASSWORD=app_password_email_anda
EMAIL_USE_TLS=True

# STORAGE (Optional - AWS S3)
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_STORAGE_BUCKET_NAME=

# THIRD PARTY API
MIDTRANS_SERVER_KEY=
MIDTRANS_CLIENT_KEY=
```

### Konfigurasi `config/settings/base.py`

```python
from pathlib import Path
from decouple import Csv, config as env

# BASE_DIR naik 2 level: config/settings/ → config/ → root project
BASE_DIR = Path(__file__).resolve().parents[2]

SECRET_KEY = env("SECRET_KEY")

DEBUG = False  # Default False; override di development.py

ALLOWED_HOSTS = env("ALLOWED_HOSTS", cast=Csv())

# Application definition
DJANGO_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]

THIRD_PARTY_APPS = []

LOCAL_APPS = ["apps.core", "apps.users"]

INSTALLED_APPS = DJANGO_APPS + LOCAL_APPS + THIRD_PARTY_APPS

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ]
        },
    }
]

WSGI_APPLICATION = "config.wsgi.application"

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Internationalization
LANGUAGE_CODE = "id-id"
TIME_ZONE = "Asia/Jakarta"
USE_I18N = True
USE_TZ = True

# Static & Media Files
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = "/media/"

# Primary key field type
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Custom User Model
AUTH_USER_MODEL = "users.User"
```

### Konfigurasi `config/settings/development.py`

```python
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

# Logging
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "INFO"},
}
```

### Konfigurasi `config/settings/production.py`

```python
from .base import *

DEBUG = False

ALLOWED_HOSTS = env("ALLOWED_HOSTS", cast=Csv())

# Database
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

MEDIA_ROOT = BASE_DIR / "media"

# Security Headers
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = "DENY"

# Static Files (dilayani Nginx langsung)
STATIC_ROOT = BASE_DIR / "staticfiles"

# Email SMTP
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = env("EMAIL_HOST")
EMAIL_PORT = env("EMAIL_PORT", cast=int, default=587)
EMAIL_HOST_USER = env("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD")
EMAIL_USE_TLS = env("EMAIL_USE_TLS", cast=bool, default=True)

# Logging (simpan ke file)
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {"format": "[{asctime}] {levelname} {name}: {message}", "style": "{"}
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
```

### Update `manage.py`

```python
#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""

import os
import sys
from decouple import config as env


def main():
    """Run administrative tasks."""
    os.environ.setdefault(
        "DJANGO_SETTINGS_MODULE",
        env("SETTINGS_MODULE", default="config.settings.development"),
    )
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
```

### Update `config/wsgi.py`

```python
"""WSGI config for config project."""

import os
from django.core.wsgi import get_wsgi_application
from decouple import config as env

os.environ.setdefault("DJANGO_SETTINGS_MODULE", env("SETTINGS_MODULE"))

application = get_wsgi_application()
```

### Update `config/asgi.py`

```python
"""ASGI config for config project."""

import os
from django.core.asgi import get_asgi_application
from decouple import config as env

os.environ.setdefault("DJANGO_SETTINGS_MODULE", env("SETTINGS_MODULE"))

application = get_asgi_application()
```

### Generate Secret Key

```bash
uv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Salin hasilnya ke `SECRET_KEY` di `.env`.

### Konfigurasi `config/urls/__init__.py`

File ini adalah **ROOT_URLCONF** — pusat routing utama project.

```python
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    # path("", include("config.urls.web")),
    # path("api/", include("config.urls.api")),
]

# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

#     from apps.core.views import custom_403, custom_404, custom_500
#     from debug_toolbar.toolbar import debug_toolbar_urls

#     urlpatterns += [
#         path("test-404/", custom_404, {"exception": Exception("Test 404")}),
#         path("test-500/", custom_500),
#         path("test-403/", custom_403, {"exception": Exception("Test 403")}),
#     ] + debug_toolbar_urls()

# handler404 = "apps.core.views.custom_404"
# handler500 = "apps.core.views.custom_500"
# handler403 = "apps.core.views.custom_403"
```

### Konfigurasi `config/urls/web.py` dan `config/urls/api.py`

Kedua file ini mengumpulkan URL dari seluruh app.

**`config/urls/web.py`:**

```python
from django.urls import path, include

urlpatterns = [
    # path("users/", include("apps.users.urls.web")),
]
```

**`config/urls/api.py`:**

```python
from django.urls import path, include

urlpatterns = [
    # path("users/", include("apps.users.urls.api")),
]
```

### Alur Routing

```
Request masuk
    │
    ▼
config/urls/__init__.py    ← ROOT_URLCONF
    │
    ├── /admin/            ← Django Admin
    ├── /                  → config/urls/web.py
    │                           └── apps/*/urls/web.py
    └── /api/              → config/urls/api.py
                                └── apps/*/urls/api.py
```

---

## 11. Custom User Model — Wajib Sebelum Migrasi Pertama

> **⚠️ Peringatan Kritis:** Custom User Model **harus dibuat sebelum `migrate` pertama**. Mengubah setelah migrasi sangat kompleks dan berisiko.

### Membuat Model di `apps/users/models.py`

```python
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Custom User Model.
    Gunakan sebagai titik ekstensi untuk field tambahan.
    misalnya: avatar, phone_number, dll.
    """

    class Meta:
        db_table = "users"
        verbose_name = "Pengguna"
        verbose_name_plural = "Pengguna"
        ordering = ["-date_joined"]

    def __str__(self):
        return self.email
```

### Mendaftarkan di `apps/users/admin.py`

```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    pass
```

### Error Handler di `apps/core/views.py`

App `core` menyediakan custom error handlers:

```python
from django.shortcuts import render
from django.http import HttpRequest, HttpResponse


def custom_404(request: HttpRequest, exception: Exception) -> HttpResponse:
    return render(request, "errors/404.html", status=404)


def custom_500(request: HttpRequest) -> HttpResponse:
    return render(request, "errors/500.html", status=500)


def custom_403(request: HttpRequest, exception: Exception) -> HttpResponse:
    return render(request, "errors/403.html", status=403)
```

Aktifkan di `config/urls/__init__.py`:

```python
handler404 = "apps.core.views.custom_404"
handler500 = "apps.core.views.custom_500"
handler403 = "apps.core.views.custom_403"
```

Selain error handlers, `apps/core` juga tempat yang tepat untuk:
- Base abstract models (`TimeStampedModel`, `SoftDeleteModel`, `UUIDModel`)
- Site-wide configuration (`SiteConfiguration`, `SeoSettings`, `FeatureFlag`)
- Common managers/querysets
- Signals & context processors yang bersifat global

---

## 12. Migrasi Database Pertama

Pastikan database PostgreSQL sudah dibuat dan dikonfigurasi di `.env`.

```bash
uv run manage.py makemigrations
uv run manage.py migrate
```

Buat superuser:

```bash
uv run manage.py createsuperuser
```

---

## 13. Verifikasi Project

```bash
uv run manage.py runserver
```

Buka browser:
- `http://127.0.0.1:8000/admin/` — Django Admin
- `http://127.0.0.1:8000/` — Landing page

---

## 14. Mengelola Dependency

### Dependency Utama (semua environment)

```bash
uv add django
uv add python-decouple
```

### Development (hanya lokal)

```bash
uv add --group dev django-debug-toolbar
uv add --group dev pytest
uv add --group dev pytest-django
uv add --group dev ruff
```

### Production (hanya server)

```bash
uv add --group prod gunicorn
uv add --group prod sentry-sdk
```

> **Catatan:** File `uv.lock` wajib di-commit agar versi dependency konsisten di semua environment.

---

## Penjelasan Folder

| Folder | Fungsi |
|---|---|
| `apps/` | Seluruh app Django |
| `apps/core/` | App inti (base models, error handlers, utility) |
| `apps/users/` | Manajemen user (registrasi, autentikasi, profil) |
| `common/` | Kode reusable (exception, mixin, pagination, permission) |
| `config/` | Pusat konfigurasi project (settings, routing) |
| `infrastructure/` | Integrasi layanan eksternal (email, storage, payment) |
| `scripts/` | Script bantuan (backup, seed, deploy) |
| `static/` | File statis (CSS, JS, images) |
| `templates/` | Template HTML |

### `selectors.py`

Query database yang kompleks atau reusable. Memisahkan logika query dari view agar mudah di-test.

### `services.py`

Business logic yang kompleks (proses pembayaran, generate laporan, workflow approval).

### `serializers.py`

Serializer untuk Django REST Framework — validasi data API, konversi object ke JSON.

### `urls/` (per app)

Memisahkan routing web dan API per app:

```
urls/
├── web.py   ← routing halaman web
└── api.py   ← routing endpoint API
```

Jika app hanya menggunakan salah satu, cukup gunakan `urls.py` tanpa folder.

---

## Referensi

- [Dokumentasi Resmi Django](https://docs.djangoproject.com/)
- [Dokumentasi UV](https://docs.astral.sh/uv/)
- [Django Best Practices — HackSoft Django Styleguide](https://github.com/HackSoftware/Django-Styleguide)
