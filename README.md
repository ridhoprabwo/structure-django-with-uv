# Django Modern Structure with UV

Template project Django modern menggunakan UV sebagai package manager, mengikuti best practice yang umum digunakan di dunia industri.

**Tech Stack:** Django — Python 3.14+ — PostgreSQL — UV

---

## Daftar Isi

1. [Tentang Template Ini](#tentang-template-ini)
2. [Fitur](#fitur)
3. [Prasyarat](#prasyarat)
4. [Menggunakan Template Ini (clone)](#menggunakan-template-ini-clone)
5. [Struktur Project](#struktur-project)
6. [Penjelasan Arsitektur](#penjelasan-arsitektur)
7. [Cara Memulai Dari Awal](#cara-memulai-dari-awal)
8. [Mengelola Dependency](#mengelola-dependency)
9. [Referensi](#referensi)

---

## Tentang Template Ini

Template ini adalah **boilerplate project Django** yang sudah diatur dengan struktur folder modern, siap pakai untuk memulai project Django skala kecil hingga besar.

**Kenapa template ini berbeda?**
- Struktur folder sudah diatur mengikuti best practice industri
- Settings terpisah per environment (development, production, test)
- Custom User Model sudah disiapkan sejak awal
- Routing dipisah antara web dan API
- Error handlers custom sudah siap
- Menggunakan UV — package manager Python paling cepat

Template ini cocok untuk:
- Developer yang ingin memulai project Django baru dengan struktur yang rapi
- Tim yang ingin standarisasi struktur project Django
- Siapa saja yang ingin belajar Django modern dengan best practice

---

## Fitur

| Fitur | Keterangan |
|---|---|
| **Django** | Versi terbaru (saat ini `>=6.0.7`) |
| **UV** | Package manager cepat, menggantikan pip |
| **Modular Apps** | Semua kode bisnis di folder `apps/`, terpisah dari konfigurasi |
| **Multi-Environment Settings** | `base.py` (shared), `development.py` (lokal), `production.py` (server), `test.py` (testing) |
| **Custom User Model** | `AUTH_USER_MODEL = "users.User"` — wajib sebelum migrasi pertama |
| **PostgreSQL** | Driver terpisah: `psycopg2-binary` (dev), `psycopg2` (prod) |
| **python-decouple** | Konfigurasi aman via file `.env` |
| **Routing Terstruktur** | Web dan API dipisah di `config/urls/` |
| **Error Handlers** | Custom 404, 500, 403 siap pakai |
| **uv.lock** | Dependency version locking untuk konsistensi semua environment |

---

## Prasyarat

Sebelum memulai, pastikan sudah terinstall:

| Tools | Keterangan | Link Download |
|---|---|---|
| **Python 3.14+** | Runtime utama Django | [python.org](https://www.python.org/downloads/) |
| **PostgreSQL** | Database utama | [postgresql.org](https://www.postgresql.org/download/) |
| **UV** | Package manager | Install di langkah pertama |

---

## Menggunakan Template Ini (clone)

Cara tercepat untuk memulai adalah clone template ini, lalu jalankan:

```bash
# Clone repository
git clone https://github.com/ridhoprabwo/django-modern-structure-with-uv.git
cd django-modern-structure-with-uv

# Hapus riwayat git template, mulai repo baru
rm -rf .git
git init

# Buat virtual environment dan install dependencies
uv venv
source .venv/bin/activate      # Linux/macOS
# .venv\Scripts\activate       # Windows (Command Prompt)
# .venv\Scripts\Activate.ps1   # Windows (PowerShell)

uv sync --group dev

# Konfigurasi environment
cp .env.example .env
```

Buka file `.env` dan isi konfigurasi berikut:

```text
SETTINGS_MODULE=config.settings.development
SECRET_KEY=generate_dengan_perintah_di_bawah
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=nama_database_anda
DB_USER=user_database_anda
DB_PASSWORD=password_database_anda
DB_HOST=127.0.0.1
DB_PORT=5432
```

Generate secret key:

```bash
uv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
# Salin hasilnya ke SECRET_KEY di .env
```

Jalankan migrasi dan verifikasi:

```bash
uv run manage.py migrate
uv run manage.py createsuperuser
uv run manage.py check
uv run manage.py runserver
```

Buka `http://127.0.0.1:8000/admin/` dan login dengan superuser yang sudah dibuat.

---

## Struktur Project

Berikut adalah struktur folder lengkap project ini beserta penjelasan fungsi masing-masing:

```
.
├── apps/                                  # Seluruh app Django
│   ├── __init__.py
│   ├── core/                              # App inti project
│   │   ├── __init__.py
│   │   ├── apps.py                        # Konfigurasi app core
│   │   ├── views.py                       # custom_404, custom_500, custom_403
│   │   ├── templatetags/                  # Custom template tags Django
│   │   │   ├── __init__.py
│   │   ├── management/commands/           # Custom management commands
│   │   │   ├── __init__.py
│   │   └── migrations/
│   │       └── __init__.py
│   └── users/                             # App manajemen user
│       ├── __init__.py
│       ├── apps.py                        # Konfigurasi app users
│       ├── models.py                      # Custom User Model (AbstractUser)
│       ├── admin.py                       # UserAdmin terdaftar di admin
│       ├── views.py                       # View functions/classes
│       ├── selectors.py                   # Query database reusable
│       ├── serializers.py                 # Serializer DRF (untuk API nanti)
│       ├── services.py                    # Business logic
│       ├── urls/                          # Routing per-app
│       │   ├── __init__.py
│       │   ├── web.py                     # Routing halaman web users
│       │   └── api.py                     # Routing endpoint API users
│       ├── migrations/
│       │   └── __init__.py
│       └── tests/                         # Unit tests
│           └── __init__.py
│
├── common/                                # Kode reusable dipakai semua app
│   ├── __init__.py
│   ├── exceptions.py                      # Custom exception classes
│   ├── mixins.py                          # Reusable view mixins
│   ├── pagination.py                      # Custom pagination
│   └── permissions.py                     # Custom permissions
│
├── config/                                # Pusat konfigurasi project
│   ├── __init__.py
│   ├── urls/                              # ROOT_URLCONF (package, bukan file)
│   │   ├── __init__.py                    # Entry point routing utama
│   │   ├── web.py                         # Kumpulan URL web dari semua app
│   │   └── api.py                         # Kumpulan URL API dari semua app
│   ├── settings/                          # Settings per environment
│   │   ├── __init__.py
│   │   ├── base.py                        # Setting dasar (shared)
│   │   ├── development.py                 # Setting untuk development lokal
│   │   ├── production.py                  # Setting untuk production server
│   │   └── test.py                        # Setting untuk testing
│   ├── wsgi.py                            # WSGI entry point
│   └── asgi.py                            # ASGI entry point (WebSocket)
│
├── docs/                                  # Dokumentasi project
│
│
├── infrastructure/                        # Integrasi layanan eksternal
│   ├── email/                             # Email service
│   ├── storage/                           # File storage (S3, dll)
│   └── payment/                           # Payment gateway
│
├── scripts/                               # Script bantuan
├── static/                                # File statis (CSS, JS, images)
│
│
├── templates/                             # Template HTML
│   └── errors/                            # Halaman error custom
│       ├── 404.html                       # Halaman tidak ditemukan
│       ├── 500.html                       # Internal server error
│       └── 403.html                       # Forbidden / tidak punya akses
│
├── .env                                   # Environment variables (RAHASIA — jangan di-commit)
├── .env.example                           # Contoh .env (aman di-commit)
├── .gitignore                             # File yang diabaikan git
├── .python-version                        # Versi Python untuk project
├── manage.py                              # CLI utama Django
├── pyproject.toml                         # Konfigurasi project dan dependencies
├── README.md                              # Dokumentasi project
└── uv.lock                                # Dependency lock file (WAJIB di-commit)
```

---

## Penjelasan Arsitektur

### Alur Routing

Ketika ada request masuk ke server, Django akan memprosesnya melalui alur berikut:

```
Browser / Client
       │
       ▼
config/urls/__init__.py        ← ROOT_URLCONF (config.urls)
       │
       ├── /admin/             → Django Admin Site
       │
       ├── /                   → config/urls/web.py
       │                            └── apps/*/urls/web.py
       │                                     └── views.py
       │
       └── /api/               → config/urls/api.py
                                     └── apps/*/urls/api.py
                                              └── views.py (API)
```

**Penjelasan:**

1. **`config/urls/__init__.py`** — Entry point (ROOT_URLCONF). Semua request dicek di sini dulu.
2. **`config/urls/web.py`** — Mengumpulkan semua URL halaman web dari seluruh app.
3. **`config/urls/api.py`** — Mengumpulkan semua URL endpoint API dari seluruh app.
4. **`apps/*/urls/web.py`** — Routing spesifik per-app untuk halaman web.
5. **`apps/*/urls/api.py`** — Routing spesifik per-app untuk API.

> **Mengapa package (`urls/`) bukan file (`urls.py`)?** Dengan package, kita bisa memisahkan routing web dan API tanpa membuat `urls.py` menjadi file yang sangat panjang. Ini lebih terstruktur dan mudah dirawat seiring bertambahnya app.

### Settings per Environment

Settings dipisah menjadi beberapa file agar konfigurasi development dan production tidak tercampur:

| File | Digunakan Saat | DEBUG | Database | Email |
|---|---|---|---|---|
| `base.py` | Semua environment (shared) | — | — | — |
| `development.py` | Development lokal | `True` | PostgreSQL | Console (terminal) |
| `production.py` | Production server | `False` | PostgreSQL | SMTP |
| `test.py` | Testing | — | SQLite (default) | — |

Cara mengganti environment:

```bash
# Di file .env, ubah nilai SETTINGS_MODULE
SETTINGS_MODULE=config.settings.development   # Untuk coding lokal
SETTINGS_MODULE=config.settings.production    # Untuk server
SETTINGS_MODULE=config.settings.test          # Untuk testing
```

> **Best practice:** Tidak perlu membuat file `.env.production` terpisah. Cukup ubah `SETTINGS_MODULE` di server production menjadi `config.settings.production`.

### Custom User Model

Django merekomendasikan untuk membuat Custom User Model **sebelum migrasi pertama**. Ini karena mengubah User Model setelah migrasi sangat kompleks dan berisiko merusak database.

**Model (`apps/users/models.py`):**

```python
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Custom User Model.
    Gunakan sebagai titik ekstensi untuk field tambahan.
    Contoh: avatar, phone_number, bio, dll.
    """

    class Meta:
        db_table = "users"
        verbose_name = "Pengguna"
        verbose_name_plural = "Pengguna"
        ordering = ["-date_joined"]

    def __str__(self):
        return self.email
```

**Admin (`apps/users/admin.py`):**

```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """UserAdmin sudah memiliki semua field dari AbstractUser."""
    pass
```

> **Catatan:** `AUTH_USER_MODEL = "users.User"` sudah diatur di `config/settings/base.py`.

### Error Handler

Halaman error custom (404, 500, 403) sudah disiapkan di `apps/core/views.py`:

```python
from django.shortcuts import render
from django.http import HttpRequest, HttpResponse


def custom_404(request: HttpRequest, exception: Exception) -> HttpResponse:
    """Halaman tidak ditemukan."""
    return render(request, "errors/404.html", status=404)


def custom_500(request: HttpRequest) -> HttpResponse:
    """Internal server error."""
    return render(request, "errors/500.html", status=500)


def custom_403(request: HttpRequest, exception: Exception) -> HttpResponse:
    """Tidak punya akses."""
    return render(request, "errors/403.html", status=403)
```

Untuk mengaktifkannya, uncomment baris berikut di `config/urls/__init__.py`:

```python
handler404 = "apps.core.views.custom_404"
handler500 = "apps.core.views.custom_500"
handler403 = "apps.core.views.custom_403"
```

Template HTML untuk halaman error ada di `templates/errors/`. Silakan isi dengan desain sesuai kebutuhan project.

### selectors.py, services.py, serializers.py

File-file ini adalah pola arsitektur yang memisahkan tanggung jawab (Separation of Concerns):

| File | Tanggung Jawab | Contoh Isi |
|---|---|---|
| **`selectors.py`** | Query database yang kompleks atau sering dipakai ulang | Filtering, search, pagination query |
| **`services.py`** | Business logic yang melibatkan banyak langkah | Proses checkout, generate laporan, workflow approval |
| **`serializers.py`** | Validasi dan konversi data untuk API | DRF Serializer (ditambahkan saat pakai Django REST Framework) |

**Mengapa dipisah?** Agar view tidak menjadi gemuk (fat view). Query dan business logic bisa di-test secara terpisah tanpa perlu HTTP request.

---

## Cara Memulai Dari Awal

Bagian ini menjelaskan langkah-langkah membuat project seperti ini **dari nol** — dari install UV sampai Django berjalan.

### 1. Install UV

UV adalah package manager untuk Python yang sangat cepat. Ia menggantikan `pip` untuk mengelola dependencies dan virtual environment.

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verifikasi instalasi:

```bash
uv --version
```

### 2. Buat Folder dan Inisialisasi Project

```bash
mkdir django-project
cd django-project
```

Inisialisasi project dengan UV:

```bash
uv init
```

Perintah ini akan membuat file berikut:
- `pyproject.toml` — Konfigurasi project dan dependencies
- `README.md` — Dokumentasi project
- `main.py` — File utama (tidak dipakai Django, hapus)

```bash
rm main.py
```

### 3. Virtual Environment

Virtual environment mengisolasi dependencies project dari sistem utama.

```bash
uv venv
```

Aktifkan virtual environment:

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

Jika berhasil, prompt akan berubah menjadi `(.venv) django-project$`.

> **Catatan:** UV secara otomatis mendeteksi versi Python yang tersedia. Untuk menentukan versi eksplisit: `uv venv --python 3.12`.

### 4. Install Dependencies

```bash
uv add django
uv add python-decouple
uv add --group dev psycopg2-binary
uv add --group prod psycopg2
```

Penjelasan masing-masing dependency:

| Package | Fungsi | Environment |
|---|---|---|
| `django` | Framework web Python | Semua |
| `python-decouple` | Membaca konfigurasi dari file `.env` | Semua |
| `psycopg2-binary` | Driver PostgreSQL untuk development | Dev |
| `psycopg2` | Driver PostgreSQL untuk production (lebih stabil) | Prod |

> **Catatan:** `psycopg2-binary` cocok untuk development. Untuk production, gunakan `psycopg2` yang dikompilasi dari source.

### 5. Buat Project Django

```bash
uv run django-admin startproject config .
```

Tanda titik (`.`) memastikan file project dibuat langsung di folder aktif, bukan di subfolder baru.

Struktur yang dihasilkan:

```
django-project/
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

### 6. Setup `.gitignore`

Buat file `.gitignore` untuk melindungi data sensitif dan file tidak perlu agar tidak ter-commit.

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
# File uv.lock WAJIB di-commit agar versi dependency konsisten.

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

# ==========================================
# PYTEST & COVERAGE
# ==========================================
.pytest_cache/
.coverage
htmlcov/
.tox/

# RUFF / LINTER CACHES
.ruff_cache/

# ==========================================
# IDE & OS FILES
# ==========================================
.idea/
.vscode/
*.swp
.DS_Store
Thumbs.db

# Data user (for development)
.user-login.txt
```

### 7. Restruktur Folder

Sekarang kita akan mengubah struktur default Django menjadi struktur modern.

#### Settings per Environment

```bash
mkdir -p config/settings
touch config/settings/__init__.py
mv config/settings.py config/settings/base.py
touch config/settings/development.py
touch config/settings/production.py
touch config/settings/test.py
```

Penjelasan:
- `base.py` — Setting yang digunakan di semua environment (shared)
- `development.py` — Setting khusus development (DEBUG=True, console email)
- `production.py` — Setting khusus production (DEBUG=False, security headers, SMTP)
- `test.py` — Setting khusus testing (bisa pakai SQLite)

#### Routing Package

```bash
mkdir config/urls
mv config/urls.py config/urls/__init__.py
touch config/urls/web.py config/urls/api.py
```

> **Mengapa diubah?** File `urls.py` diubah menjadi package (`urls/`) agar kita bisa memisahkan routing web dan API tanpa membuat satu file menjadi sangat panjang.

#### Folder Pendukung

```bash
mkdir apps common docs infrastructure scripts static templates templates/errors
touch apps/__init__.py common/__init__.py infrastructure/__init__.py
touch templates/errors/404.html templates/errors/500.html templates/errors/403.html
```

Penjelasan folder:
- `apps/` — Semua app Django (core, users, dan app lainnya)
- `common/` — Kode yang dipakai bersama (exceptions, mixins, permissions)
- `docs/` — Dokumentasi project
- `infrastructure/` — Integrasi layanan eksternal (email, storage, payment)
- `scripts/` — Script bantuan (backup, seed data, deploy)
- `static/` — File statis (CSS, JavaScript, images)
- `templates/errors/` — Template halaman error custom

### 8. Buat App Users

App `users` menangani autentikasi, registrasi, dan profil user.

```bash
uv run manage.py startapp users apps/users
```

Tambahkan struktur folder tambahan:

```bash
mkdir -p apps/users/urls apps/users/tests
touch apps/users/urls/__init__.py apps/users/urls/web.py apps/users/urls/api.py
touch apps/users/tests/__init__.py
touch apps/users/selectors.py apps/users/serializers.py apps/users/services.py
```

### 9. Buat App Core

App `core` adalah app inti yang menyimpan base models, custom error handlers, site-wide configuration, dan utility yang membutuhkan model atau migration.

```bash
uv run manage.py startapp core apps/core
mkdir -p apps/core/templatetags
touch apps/core/templatetags/__init__.py
```

### 10. Update `apps.py`

Ubah konfigurasi app agar nama module-nya sesuai dengan struktur folder.

**`apps/users/apps.py`:**

```python
from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.users"
    label = "users"
    verbose_name = "Authentication and Authorization"
```

> Parameter `name = "apps.users"` wajib menggunakan full path module, bukan `"users"`.

**`apps/core/apps.py`:**

```python
from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.core"
```

### 11. Konfigurasi Environment Variables

```bash
touch .env .env.example
```

File `.env` menyimpan konfigurasi rahasia (tidak di-commit). File `.env.example` adalah template-nya (aman di-commit).

Isi `.env`:

```text
# ==========================================
# CORE DJANGO SETTINGS
# ==========================================
# SETTINGS_MODULE disesuaikan untuk development, production atau test.
SETTINGS_MODULE=config.settings.development
SECRET_KEY=ganti_dengan_secret_key_yang_panjang_dan_acak
# ALLOWED_HOSTS disesuaikan environment:
# Development: 127.0.0.1,localhost
# Production: domain-asli.com,www.domain-asli.com
ALLOWED_HOSTS=127.0.0.1,localhost

# CSRF_TRUSTED_ORIGINS — domain/ip yang diizinkan kirim POST
# Development: http://localhost,http://127.0.0.1
# Production: https://domain-asli.com,https://www.domain-asli.com
CSRF_TRUSTED_ORIGINS=http://localhost,http://127.0.0.1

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

### 12. Salin File Konfigurasi

Setelah struktur folder siap, salin konten file konfigurasi berikut ke project kamu.

#### `config/settings/base.py`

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
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"
    },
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

#### `config/settings/development.py`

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

# CSRF — domain/ip yang diizinkan kirim POST request
# Override di .env kalau butuh origin tambahan
CSRF_TRUSTED_ORIGINS = env(
    "CSRF_TRUSTED_ORIGINS", cast=Csv(), default="http://localhost,http://127.0.0.1"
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
```

#### `config/settings/production.py`

```python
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

STATIC_ROOT = BASE_DIR / "staticfiles"

STORAGES = {
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.ManifestStaticFilesStorage"
    }
}

MEDIA_ROOT = BASE_DIR / "media"

# ==========================================
# SECURITY HEADERS
# ==========================================

# Isi dengan domain asli, contoh: ["https://example.com"]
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
SESSION_COOKIE_AGE = 259200  # 3 hari
SESSION_SAVE_EVERY_REQUEST = True

# ==========================================
# EMAIL SMTP
# ==========================================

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

#### `manage.py`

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

#### `config/wsgi.py`

```python
"""WSGI config for config project."""

import os
from django.core.wsgi import get_wsgi_application
from decouple import config as env

os.environ.setdefault("DJANGO_SETTINGS_MODULE", env("SETTINGS_MODULE"))

application = get_wsgi_application()
```

#### `config/asgi.py`

```python
"""ASGI config for config project."""

import os
from django.core.asgi import get_asgi_application
from decouple import config as env

os.environ.setdefault("DJANGO_SETTINGS_MODULE", env("SETTINGS_MODULE"))

application = get_asgi_application()
```

#### `config/urls/__init__.py`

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


# Melayani file media saat development lokal.
# Di production, tugas ini diambil alih oleh Nginx.
# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

#     from apps.core.views import custom_403, custom_404, custom_500
#     from debug_toolbar.toolbar import debug_toolbar_urls

#     urlpatterns += [
#         path("test-404/", custom_404, {"exception": Exception("Test 404")}),
#         path("test-500/", custom_500),
#         path("test-403/", custom_403, {"exception": Exception("Test 403")}),
#     ] + debug_toolbar_urls()

# Aktifkan error handler setelah selesai:
# handler404 = "apps.core.views.custom_404"
# handler500 = "apps.core.views.custom_500"
# handler403 = "apps.core.views.custom_403"
```

#### `config/urls/web.py`

```python
from django.urls import path, include

urlpatterns = [
    # path("users/", include("apps.users.urls.web")),
]
```

#### `config/urls/api.py`

```python
from django.urls import path, include

urlpatterns = [
    # path("users/", include("apps.users.urls.api")),
]
```

#### `apps/users/models.py`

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

#### `apps/users/admin.py`

```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    pass
```

#### `apps/core/views.py`

```python
from django.shortcuts import render
from django.http import HttpRequest, HttpResponse


def custom_404(request: HttpRequest, exception: Exception) -> HttpResponse:
    """Halaman 404 kustom."""
    return render(request, "errors/404.html", status=404)


def custom_500(request: HttpRequest) -> HttpResponse:
    """Halaman 500 kustom."""
    return render(request, "errors/500.html", status=500)


def custom_403(request: HttpRequest, exception: Exception) -> HttpResponse:
    """Halaman 403 kustom."""
    return render(request, "errors/403.html", status=403)
```

#### `config/settings/test.py`

File ini bisa dikosongkan atau diisi untuk konfigurasi testing:

```python
from .base import *

# Testing biasanya pakai SQLite agar cepat
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}
```

### 13. Generate Secret Key & Migrasi

```bash
# Generate secret key
uv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
# Salin hasilnya ke SECRET_KEY di .env
```

**PENTING — Custom User Model:** Karena kita sudah membuat Custom User Model di `apps/users/models.py` dan mendaftarkannya di `AUTH_USER_MODEL`, migrasi harus dilakukan sekarang.

```bash
uv run manage.py makemigrations
uv run manage.py migrate
```

Buat superuser untuk mengakses admin:

```bash
uv run manage.py createsuperuser
```

### 14. Verifikasi Project

Jalankan Django system check untuk memastikan tidak ada konfigurasi yang salah:

```bash
uv run manage.py check
```

Jika output: `System check identified no issues (0 silenced)`, berarti semua konfigurasi sudah benar.

Jalankan development server:

```bash
uv run manage.py runserver
```

Buka browser dan akses:

| URL | Fungsi |
|---|---|
| `http://127.0.0.1:8000/admin/` | Django Admin (login dengan superuser) |
| `http://127.0.0.1:8000/` | Halaman utama (kosong, siap diisi) |

---

## Mengelola Dependency

### Menambah Dependency Baru

```bash
# Untuk semua environment
uv add <nama-package>

# Contoh
uv add pillow                    # Pengolahan gambar
uv add djangorestframework       # REST API framework
```

### Development Dependency (hanya lokal)

```bash
uv add --group dev <nama-package>

# Contoh
uv add --group dev django-debug-toolbar   # Debugging queries
uv add --group dev pytest                  # Testing framework
uv add --group dev ruff                    # Linter & formatter
```

### Production Dependency (hanya server)

```bash
uv add --group prod <nama-package>

# Contoh
uv add --group prod gunicorn      # WSGI server
uv add --group prod sentry-sdk    # Error monitoring
```

### Update Dependency

```bash
# Update semua dependency
uv sync --upgrade

# Update ke versi terbaru
uv add django

# Pin ke versi tertentu
uv add "django>=6.0.7"
```

### Melihat dan Menghapus

```bash
# Lihat semua package terinstall
uv pip list

# Menampilkan versi saat ini dan versi terbaru
uv pip list --outdated

# Hapus package
uv remove <nama-package>
uv remove --group dev <nama-package>
```

> **Catatan Penting:** File `uv.lock` **wajib di-commit** ke repository. File ini memastikan versi dependency konsisten di semua environment (lokal, staging, production).

---

## Referensi

- [Dokumentasi Resmi Django](https://docs.djangoproject.com/)
- [Dokumentasi UV](https://docs.astral.sh/uv/)
- [Django Best Practices — HackSoft Django Styleguide](https://github.com/HackSoftware/Django-Styleguide)
- [Custom User Model — Django Docs](https://docs.djangoproject.com/en/stable/topics/auth/customizing/#using-a-custom-user-model-when-starting-a-project)
- [python-decouple](https://github.com/henriquebastos/python-decouple)
