# Panduan Memulai Project Django Modern dengan UV

> Panduan ini menjelaskan langkah-langkah memulai project Django menggunakan UV sebagai package manager, mengikuti best practice yang umum digunakan di dunia industri.

---

## Daftar Isi

1. [Install UV](#1-install-uv)
2. [Membuat Folder Project](#2-membuat-folder-project)
3. [Inisialisasi Project UV](#3-inisialisasi-project-uv)
4. [Membuat Virtual Environment](#4-membuat-virtual-environment)
5. [Mengaktifkan Virtual Environment](#5-mengaktifkan-virtual-environment)
6. [Setup .gitignore Awal](#6-setup-gitignore-awal)
7. [Menginstall Django dan Dependency Awal](#7-menginstall-django-dan-dependency-awal)
8. [Membuat Project Django](#8-membuat-project-django)
9. [Membangun Struktur Folder Project](#9-membangun-struktur-folder-project)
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

Perintah ini akan menghasilkan beberapa file berikut:

```
pyproject.toml
README.md
main.py        ← hapus, tidak digunakan di Django
```

Hapus file `main.py` karena tidak dibutuhkan:
```bash
rm main.py
```

---

## 4. Membuat Virtual Environment

```bash
uv venv
```

Perintah ini akan membuat folder `.venv/` yang menyimpan seluruh dependency project secara terisolasi dari sistem utama.

> **Catatan:** UV secara otomatis mendeteksi versi Python yang tersedia. Untuk menentukan versi secara eksplisit, gunakan `uv venv --python 3.12`.

---

## 5. Mengaktifkan Virtual Environment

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

Jika berhasil aktif, nama environment `(.venv)` akan muncul di awal baris terminal.

---

## 6. Setup `.gitignore` Awal

> **Penting:** Buat `.gitignore` sebelum `git init` atau commit pertama agar file sensitif dan tidak perlu tidak ikut ter-commit.

Buat file `.gitignore` di root project:

```text
# ==========================================
# PYTHON & ENVIRONMENT
# ==========================================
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
# File uv.lock WAJIB di-commit agar versi dependency konsisten di semua environment.

# ==========================================
# DJANGO
# ==========================================
.env
.env.production
.env.local

# Database lokal (SQLite)
db.sqlite3
db.sqlite3-journal

# Media dan Static (Hasil collectstatic)
/media/
/staticfiles/

# ==========================================
# LOGS & CACHE
# ==========================================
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

# ==========================================
# IDE & OS FILES
# ==========================================
.idea/
.vscode/
*.swp
.DS_Store
Thumbs.db
```

---

## 7. Menginstall Django dan Dependency Awal

Install Django beserta dependency yang hampir selalu dibutuhkan di awal project:

```bash
uv add django
uv add python-decouple
uv add --group dev psycopg2-binary   # Gunakan psycopg2-binary untuk development
uv add --group prod psycopg2         # Gunakan psycopg2 untuk production
```

Keterangan:
- `python-decouple` — membaca konfigurasi dari file `.env`
- `psycopg2-binary` & `psycopg2` — koneksi ke database PostgreSQL

> **Catatan:** `psycopg2-binary` cocok untuk development lokal. Untuk production, gunakan `psycopg2` yang dikompilasi dari source agar lebih stabil.

---

## 8. Membuat Project Django

```bash
uv run django-admin startproject config .
```

Tanda titik (`.`) memastikan file project dibuat langsung di folder aktif, bukan di subfolder baru.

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

## 9. Membuat App Django

### Pindahkan File Konfigurasi ke `config/settings/`

Sebelum membuat app, pindahkan `settings.py` ke dalam folder `config/settings/`:

```bash
mkdir -p config/settings
touch config/settings/__init__.py
mv config/settings.py config/settings/base.py
```

Buat file `development.py` dan `production.py`:
```bash
touch config/settings/development.py
touch config/settings/production.py
touch config/settings/test.py
```

### Membuat Folder `apps` dan App `users`

```bash
mkdir apps
touch apps/__init__.py
```

Buat app Django menggunakan perintah berikut:
```bash
uv run manage.py startapp users apps/users
```

Keterangan:
- `users` — nama app
- `apps/users` — lokasi penyimpanan app

### Membuat App `core`

App `core` berfungsi sebagai **app inti** yang menyimpan base models, site-wide configuration, custom error handlers, dan utility yang membutuhkan model/migration.

```bash
uv run manage.py startapp core apps/core
```

### Mengubah Konfigurasi `apps.py`

Buka `apps/users/apps.py`, ubah nilai `name`:

```python
from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.users"  # wajib menggunakan full path module
```

### Mengubah Konfigurasi `apps/core/apps.py`

```python
from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.core"
```

---

## 10. Membangun Struktur Folder Project

Buat struktur folder lengkap sekarang sebelum mulai menulis kode, agar project rapi sejak awal.

### Struktur Akhir Project

```
django_project/
├── apps/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── apps.py
│   │   ├── views.py
│   │   ├── management/
│   │   │   ├── __init__.py
│   │   │   └── commands/
│   │   │       └── __init__.py
│   │   └── migrations/
│   │       └── __init__.py
│   └── users/
│       ├── management/
│       │   ├── __init__.py
│       │   └── commands/
│       │       └── __init__.py
│       ├── migrations/
│       │   └── __init__.py
│       ├── tests/
│       │   └── __init__.py
│       ├── urls/
│       │   ├── __init__.py
│       │   ├── api.py
│       │   └── web.py
│       ├── __init__.py
│       ├── admin.py
│       ├── apps.py
│       ├── models.py
│       ├── selectors.py
│       ├── serializers.py
│       ├── services.py
│       └── views.py
│
├── common/
│   ├── __init__.py
│   ├── exceptions.py
│   ├── mixins.py
│   ├── pagination.py
│   └── permissions.py
│
├── config/
│   ├── __init__.py
│   ├── routing/
│   │   ├── __init__.py
│   │   ├── api.py
│   │   └── web.py
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── production.py
│   │   └── test.py
│   ├── handlers.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── docs/
├── infrastructure/
│   ├── email/
│   ├── storage/
│   └── payment/
│
├── logs/
├── media/
├── scripts/
├── static/
├── templates/
├── .env
├── .env.example
├── .gitignore
├── .python-version
├── manage.py
├── pyproject.toml
├── README.md
└── uv.lock
```

### Penjelasan Folder Utama

#### `apps/`
Seluruh app Django. Pendekatan ini memisahkan kode bisnis dari konfigurasi project.

- `apps/core/` — App inti untuk base models, site-wide configuration, custom error handlers, dan utility yang butuh model/migration.
- `apps/users/` — App untuk manajemen user (registrasi, autentikasi, profil).

#### `common/`
Kode reusable yang dipakai bersama oleh banyak app, seperti custom exception, mixin, dan pagination.

#### `config/`
Pusat konfigurasi project (settings, routing).

> **Catatan:** Custom error handlers (404, 500, 403) letakkan di `apps/core/views.py`.

#### `infrastructure/`
Integrasi layanan eksternal (email, storage, payment gateway).

#### `docs/`
Dokumentasi project: deployment guide, API docs, arsitektur.

#### `scripts/`
Script bantuan: backup database, seed data, deployment helper.

#### `logs/`
File log aplikasi. Folder ini masuk `.gitignore`.

### Penjelasan Arsitektur File App Django

#### `selectors.py`
Berisi query database yang kompleks atau reusable:
- Query filtering
- Reusable queryset
- Data retrieval logic

Tujuannya agar query tidak tersebar di banyak view dan mudah di-test secara terpisah.

#### `services.py`
Berisi business logic yang kompleks:
- Proses pembayaran
- Generate laporan
- Workflow approval

Tujuannya agar business logic tidak menumpuk di view atau model (prinsip Fat Service, Thin View).

#### `serializers.py`
Berisi serializer, biasanya bersama Django REST Framework:
- Validasi data API
- Konversi object ke JSON
- Parsing request API

#### `management/`
Digunakan untuk custom Django management command:
```bash
python manage.py seed_users
```

#### `urls/`
Digunakan untuk memisahkan routing:
```
urls/
├── web.py   ← routing halaman web
└── api.py   ← routing endpoint API
```

Jika app hanya menggunakan salah satu (web atau API), cukup gunakan `urls.py` tanpa membuat folder.

#### `apps/core/views.py` (khusus core)

App `core` menyediakan **custom error handlers** (404, 500, 403) yang bisa diaktifkan di `config/urls.py`:

```python
handler404 = "apps.core.views.custom_404"
handler500 = "apps.core.views.custom_500"
handler403 = "apps.core.views.custom_403"
```

Selain error handlers, `apps/core` juga tempat yang tepat untuk:
- **Base abstract models** — `TimeStampedModel`, `SoftDeleteModel`, `UUIDModel`
- **Site-wide configuration** — `SiteConfiguration`, `SeoSettings`, `FeatureFlag`
- **Common managers/querysets** — reusable di semua app
- **Signals & context processors** — yang bersifat global

---

## 11. Konfigurasi Awal Django

### Membuat File `.env` dan `.env.example`

```bash
touch .env .env.example
```

Isi file `.env` (dan salin strukturnya ke `.env.example` tanpa nilai sensitif):

```text
# ==========================================
# CORE DJANGO SETTINGS
# ==========================================
# SETTINGS_MODULE disesuaikan untuk development, production atau test.
SETTINGS_MODULE=config.settings.development
SECRET_KEY=ganti_dengan_secret_key_yang_panjang_dan_acak
ALLOWED_HOSTS=127.0.0.1,localhost

# ==========================================
# DATABASE (PostgreSQL)
# ==========================================
DB_NAME=nama_database_anda
DB_USER=user_database_anda
DB_PASSWORD=password_database_anda
DB_HOST=127.0.0.1
DB_PORT=5432

# ==========================================
# EMAIL SMTP
# ==========================================
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=email_anda@gmail.com
EMAIL_HOST_PASSWORD=app_password_email_anda
EMAIL_USE_TLS=True

# ==========================================
# STORAGE (Optional - AWS S3)
# ==========================================
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_STORAGE_BUCKET_NAME=

# ==========================================
# THIRD PARTY API
# ==========================================
MIDTRANS_SERVER_KEY=
MIDTRANS_CLIENT_KEY=
```

### Konfigurasi `config/settings/base.py`

Ganti seluruh isi `base.py` dengan konfigurasi berikut:

```python
from pathlib import Path
from decouple import Csv, config as env

# BASE_DIR naik 2 level: config/settings/ → config/ → root project
BASE_DIR = Path(__file__).resolve().parents[2]

SECRET_KEY = env("SECRET_KEY")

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

LOCAL_APPS = [
    "apps.core",
    "apps.users",
]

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
            ],
        },
    },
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

# Custom User Model — wajib didefinisikan di sini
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

# Django Debug Toolbar (opsional, install dulu: uv add --dev django-debug-toolbar)
# INSTALLED_APPS += ["debug_toolbar"]
# MIDDLEWARE += ["debug_toolbar.middleware.DebugToolbarMiddleware"]
# INTERNAL_IPS = ["127.0.0.1"]

# Logging
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {"class": "logging.StreamHandler"},
    },
    "root": {
        "handlers": ["console"],
        "level": "INFO",
    },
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
    "root": {
        "handlers": ["file"],
        "level": "WARNING",
    },
}
```

### Update `manage.py`

Ubah agar Django membaca `SETTINGS_MODULE` dari file `.env`:

```python
#!/usr/bin/env python
import os
import sys
from decouple import config as env


def main():
    os.environ.setdefault(
        "DJANGO_SETTINGS_MODULE",
        env("SETTINGS_MODULE", default="config.settings.development"),
    )
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
```

### Update `config/wsgi.py`

```python
import os
from decouple import config as env
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", env("SETTINGS_MODULE"))
application = get_wsgi_application()
```

### Update `config/asgi.py`

```python
import os
from decouple import config as env
from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", env("SETTINGS_MODULE"))
application = get_asgi_application()
```

### Generate Secret Key

Jalankan perintah berikut untuk menghasilkan secret key yang aman:

```bash
uv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Salin hasilnya ke variabel `SECRET_KEY` di file `.env`.

### Konfigurasi `config/urls.py`
File ini adalah **pusat routing utama project**. Semua request yang masuk akan diperiksa di sini terlebih dahulu sebelum diteruskan ke tempat yang sesuai.

Untuk saat ini, gunakan konfigurasi berikut sebagai titik awal:

```python
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    # Aktifkan setelah file config/routing/web.py dan api.py dibuat
    # path("", include("config.routing.web")), # Routing halaman web
    # path("api/", include("config.routing.api")),  # Routing endpoint API
]

# Melayani file media (foto upload, dll) saat development lokal.
# Di production, tugas ini diambil alih oleh Nginx.
# Aktifkan jika sudah menggunakan /media/.
# if settings.DEBUG:
#    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Aktifkan setelah file apps/core/views.py dibuat
# handler404 = "apps.core.views.custom_404"
# handler500 = "apps.core.views.custom_500"
# handler403 = "apps.core.views.custom_403"
```

> **Mengapa baris routing dikomentari dulu?** File `config/routing/web.py` dan `config/routing/api.py` sudah dibuat tapi masih kosong. Django tidak akan error selama `urlpatterns = []` ada di dalamnya. Aktifkan baris ini setelah mulai menambahkan URL ke file routing tersebut.

### Konfigurasi `config/routing/web.py` dan `config/routing/api.py`

Kedua file ini berperan sebagai **pengumpul URL** dari seluruh app yang ada di project. Untuk saat ini, isi keduanya dengan `urlpatterns` kosong agar Django tidak error.

#### `config/routing/web.py`

```python
from django.urls import path

# Tambahkan URL halaman web dari setiap app di sini.
# Contoh setelah app siap:
# from django.urls import path, include
# urlpatterns = [
#     path("users/", include("apps.users.urls.web")),
# ]

urlpatterns = []
```

#### `config/routing/api.py`

```python
from django.urls import path

# Tambahkan URL endpoint API dari setiap app di sini.
# Contoh setelah app siap:
# from django.urls import path, include
# urlpatterns = [
#     path("users/", include("apps.users.urls.api")),
# ]

urlpatterns = []
```

>**Catatan:** Kedua file ini akan terus diperbarui seiring bertambahnya app baru di project. Setiap kali membuat app baru, daftarkan URL-nya di sini — bukan langsung di `config/urls.py`.

```
Request masuk
    │
    ▼
config/urls.py     ← Pintu utama, meneruskan ke routing yang tepat
    │
    ├── /admin/    ← Django Admin (langsung ditangani)
    ├── /...       ── config/routing/web.py ← Kumpulan URL web semua app
    └── /api/...   ── config/routing/api.py ← Kumpulan URL API semua app
                                │
                                └── apps/users/urls/web.py  (atau api.py)
                                        │
                                        └── views.py
```

---

## 12. Custom User Model — Wajib Sebelum Migrasi Pertama

> **⚠️ Peringatan Kritis:** Custom User Model **harus dibuat sebelum menjalankan `migrate` pertama kali**. Mengubah User Model setelah migrasi pertama sangat kompleks dan berisiko merusak database.

Membuat Custom User Model adalah best practice yang sangat dianjurkan di Django, bahkan [disebutkan langsung di dokumentasi resmi Django](https://docs.djangoproject.com/en/stable/topics/auth/customizing/#using-a-custom-user-model-when-starting-a-project).

### Membuat Model di `apps/users/models.py`

```python
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """
    Custom User Model.
    Gunakan model ini sebagai titik ekstensi untuk field tambahan di masa depan,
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

### Pastikan `AUTH_USER_MODEL` sudah ada di `base.py`

```python
AUTH_USER_MODEL = "users.User"
```

---

## 13. Migrasi Database Pertama

Setelah Custom User Model selesai dibuat, pastikan database sudah dibuat dan dikoneksikan pada config database django melalui file `.env`, setelah itu jalankan migrasi:

```bash
uv run manage.py makemigrations
uv run manage.py migrate
```

Kemudian buat superuser:

```bash
uv run manage.py createsuperuser
```

---

## 14. Verifikasi Project

Jalankan development server untuk memastikan semua konfigurasi berjalan dengan benar:

```bash
uv run manage.py runserver
```

Buka browser dan akses:
- `http://127.0.0.1:8000/` — Halaman utama Django
- `http://127.0.0.1:8000/admin/` — Django Admin

Jika halaman terbuka tanpa error, project siap untuk dikembangkan lebih lanjut.

---

## 15. Mengelola Dependency

UV mendukung pemisahan dependency berdasarkan environment, membuat project lebih rapi dan terkontrol.

### Dependency Utama

Digunakan di seluruh environment:

```bash
uv add pillow              # Pengolahan gambar
uv add python-decouple     # Membaca file .env
```

### Development Dependency

Digunakan hanya saat development lokal:

```bash
uv add --group dev django-debug-toolbar  # Debugging Django
uv add --group dev pytest                # Testing
uv add --group dev pytest-django         # Plugin pytest untuk Django
uv add --group dev ruff                  # Linter dan formatter
uv add --group dev factory-boy           # Data factory untuk testing
uv add --group dev psycopg2-binary       # Koneksi PostgreSQL (development)
```

### Production Dependency

Digunakan khusus di server production:

```bash
uv add --group prod gunicorn  # WSGI server
uv add --group prod sentry-sdk # Error monitoring (opsional)
uv add --group prod psycopg2 # Koneksi PostgreSQL (production)
```

> **Catatan:** File `uv.lock` wajib di-commit ke repository agar versi dependency konsisten di semua environment (lokal, staging, production).

---

## Referensi

- [Dokumentasi Resmi Django](https://docs.djangoproject.com/)
- [Dokumentasi UV](https://docs.astral.sh/uv/)
- [Django Best Practices — HackSoft Django Styleguide](https://github.com/HackSoftware/Django-Styleguide)