# Django Modern Structure with UV

Template/boilerplate project Django menggunakan UV sebagai package manager, mengikuti best practice industri.

**Django** (latest) — Python 3.14+ — PostgreSQL — UV

---

## Daftar Isi

1. [Fitur](#fitur)
2. [Struktur Project](#struktur-project)
3. [Prasyarat](#prasyarat)
4. [Cara Memulai (dari awal)](#cara-memulai-dari-awal)
5. [Menggunakan Template Ini (clone)](#menggunakan-template-ini-clone)
6. [Penjelasan Arsitektur](#penjelasan-arsitektur)
7. [Mengelola Dependency](#mengelola-dependency)

---

## Fitur

- **Django** — versi terbaru
- **UV** — package manager cepat, menggantikan pip
- **Struktur modular** — `apps/` terpisah dari konfigurasi
- **Settings per environment** — base, development, production, test
- **Custom User Model** — sejak awal (best practice)
- **PostgreSQL** — driver terpisah dev (`psycopg2-binary`) / prod (`psycopg2`)
- **python-decouple** — konfigurasi dari file `.env`
- **Routing terstruktur** — web dan API dipisah di `config/urls/`
- **Error handlers** — custom 404, 500, 403 siap pakai

---

## Struktur Project

```
.
├── apps/
│   ├── __init__.py
│   ├── core/                    # App inti
│   │   ├── views.py             # custom_404, custom_500, custom_403
│   │   ├── apps.py
│   │   ├── templatetags/        # Custom template tags
│   │   ├── management/commands/ # Custom management commands
│   │   └── migrations/
│   └── users/                   # Manajemen user
│       ├── models.py            # Custom User (AbstractUser)
│       ├── admin.py             # UserAdmin terdaftar
│       ├── apps.py
│       ├── views.py
│       ├── selectors.py         # Query database reusable
│       ├── serializers.py       # DRF serializers (nanti)
│       ├── services.py          # Business logic
│       ├── urls/
│       │   ├── __init__.py
│       │   ├── web.py           # Routing halaman web users
│       │   └── api.py           # Routing API users
│       ├── migrations/
│       └── tests/
├── common/                      # Kode reusable (exceptions, mixins, pagination, permissions)
├── config/
│   ├── __init__.py
│   ├── urls/                    # ROOT_URLCONF (package)
│   │   ├── __init__.py          # Entry point routing
│   │   ├── web.py               # Kumpulan URL web semua app
│   │   └── api.py               # Kumpulan URL API semua app
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py              # Setting dasar
│   │   ├── development.py       # Setting lokal
│   │   ├── production.py        # Setting server
│   │   └── test.py              # Setting testing
│   ├── wsgi.py
│   └── asgi.py
├── docs/                        # Dokumentasi
├── infrastructure/              # Integrasi eksternal (email, storage, payment)
├── scripts/                     # Script bantuan
├── static/                      # File statis (CSS, JS, images)
├── templates/
│   └── errors/                  # Template halaman error
│       ├── 404.html
│       ├── 500.html
│       └── 403.html
├── .env.example
├── .gitignore
├── .python-version
├── manage.py
├── pyproject.toml
└── uv.lock
```

---

## Prasyarat

- **Python 3.14+** — [Download Python](https://www.python.org/downloads/)
- **PostgreSQL** — [Download PostgreSQL](https://www.postgresql.org/download/)
- **UV** — package manager (install di bawah)

---

## Cara Memulai (dari awal)

### 1. Install UV

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verifikasi:
```bash
uv --version
```

### 2. Buat Folder Project

```bash
mkdir django_project
cd django_project
```

### 3. Inisialisasi Project

```bash
uv init
rm main.py                          # Hapus, tidak dipakai Django
```

### 4. Virtual Environment

```bash
uv venv
source .venv/bin/activate           # Linux/macOS
# .venv\Scripts\activate           # Windows
```

### 5. Install Dependencies

```bash
uv add django                           # Versi terbaru
uv add python-decouple
uv add --group dev psycopg2-binary  # Development
uv add --group prod psycopg2        # Production
```

### 6. Buat Project Django

```bash
uv run django-admin startproject config .
```

### 7. Ubah Struktur Folder

```bash
# Settings per environment
mkdir -p config/settings
touch config/settings/__init__.py
mv config/settings.py config/settings/base.py
touch config/settings/development.py
touch config/settings/production.py
touch config/settings/test.py

# Routing package (gantikan urls.py)
mkdir config/urls
mv config/urls.py config/urls/__init__.py
touch config/urls/web.py
touch config/urls/api.py

# Folder pendukung
mkdir apps common infrastructure scripts static templates
touch apps/__init__.py common/__init__.py infrastructure/__init__.py
mkdir templates/errors
touch templates/errors/404.html templates/errors/500.html templates/errors/403.html
touch static/.gitkeep docs/.gitkeep
```

### 8. Buat App

```bash
# App users
uv run manage.py startapp users apps/users
mkdir -p apps/users/urls apps/users/tests
touch apps/users/urls/__init__.py apps/users/urls/web.py apps/users/urls/api.py
touch apps/users/tests/__init__.py
touch apps/users/selectors.py apps/users/serializers.py apps/users/services.py

# App core
uv run manage.py startapp core apps/core
mkdir -p apps/core/templatetags
touch apps/core/templatetags/__init__.py
```

### 9. Update `apps/users/apps.py`

```python
from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.users"
    label = "users"
    verbose_name = "Authentication and Authorization"
```

### 10. Update `apps/core/apps.py`

```python
from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.core"
```

### 11. Konfigurasi `.env`

```bash
touch .env .env.example
```

Isi `.env`:

```text
SETTINGS_MODULE=config.settings.development
SECRET_KEY=ganti_dengan_secret_key_yang_panjang_dan_acak
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=nama_database_anda
DB_USER=user_database_anda
DB_PASSWORD=password_database_anda
DB_HOST=127.0.0.1
DB_PORT=5432

EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=email_anda@gmail.com
EMAIL_HOST_PASSWORD=app_password_email_anda
EMAIL_USE_TLS=True
```

### 12. Salin Isi File Konfigurasi

Salin isi file dari template ini ke project kamu:

- `config/settings/base.py` — [lihat isinya](#konfigurasi-basesettingspy)
- `config/settings/development.py` — [lihat isinya](#konfigurasi-developmentsettingspy)
- `config/settings/production.py` — [lihat isinya](#konfigurasi-productionsettingspy)
- `manage.py` — [lihat isinya](#managepy)
- `config/wsgi.py` — [lihat isinya](#configwsgipy)
- `config/asgi.py` — [lihat isinya](#configasgipy)
- `config/urls/__init__.py` — [lihat isinya](#configurls__init__py)
- `apps/users/models.py` — [lihat isinya](#custom-user-model)
- `apps/users/admin.py` — [lihat isinya](#daftarkan-di-admin)
- `apps/core/views.py` — [lihat isinya](#error-handler)

### 13. Generate Secret Key

```bash
uv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Salin hasilnya ke `SECRET_KEY` di `.env`.

### 14. Migrasi Database

```bash
uv run manage.py makemigrations
uv run manage.py migrate
uv run manage.py createsuperuser
```

### 15. Verifikasi

```bash
uv run manage.py check
uv run manage.py runserver
```

Buka `http://127.0.0.1:8000/admin/` di browser.

---

## Menggunakan Template Ini (clone)

Kalau sudah punya template ini di GitHub, tinggal clone:

```bash
git clone https://github.com/ridhoprabwo/django-modern-structure-with-uv.git
cd django-modern-structure-with-uv
rm -rf .git                      # Hapus riwayat git template
git init                         # Init repo baru

uv venv
source .venv/bin/activate
uv sync --group dev

cp .env.example .env
# Edit .env — isi SECRET_KEY, DB_NAME, DB_USER, DB_PASSWORD, dll

uv run manage.py migrate
uv run manage.py createsuperuser
uv run manage.py runserver
```

---

## Penjelasan Arsitektur

### Alur Routing

```
Request → config/urls/__init__.py        ← ROOT_URLCONF
                ├── /admin/              → Django Admin
                ├── /                    → config/urls/web.py
                │                            └── apps/*/urls/web.py
                └── /api/                → config/urls/api.py
                                             └── apps/*/urls/api.py
```

`config/urls/__init__.py` adalah ROOT_URLCONF (lihat `ROOT_URLCONF = "config.urls"` di `base.py`). Semua request masuk lewat sini.

### Settings per Environment

| File | Fungsi |
|---|---|
| `base.py` | Setting bersama (shared) — tidak pernah diubah langsung |
| `development.py` | `from .base import *` + DEBUG=True, PostgreSQL, console email |
| `production.py` | `from .base import *` + DEBUG=False, security headers, SMTP |
| `test.py` | Setting untuk testing (bisa pakai SQLite) |

Ganti environment dengan mengubah `SETTINGS_MODULE` di `.env`:

```text
SETTINGS_MODULE=config.settings.development   # Lokal
SETTINGS_MODULE=config.settings.production    # Server
```

### Custom User Model

Best practice yang [dianjurkan Django](https://docs.djangoproject.com/en/stable/topics/auth/customizing/#using-a-custom-user-model-when-starting-a-project). Wajib dibuat **sebelum migrasi pertama**.

```python
# apps/users/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    class Meta:
        db_table = "users"
        verbose_name = "Pengguna"
        verbose_name_plural = "Pengguna"
        ordering = ["-date_joined"]

    def __str__(self):
        return self.email
```

```python
# apps/users/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    pass
```

### Error Handler

Custom halaman error 404, 500, 403 di `apps/core/views.py`:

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

### selectors.py, services.py, serializers.py

| File | Fungsi |
|---|---|
| `selectors.py` | Query database kompleks/reusable — pisahkan dari view agar mudah di-test |
| `services.py` | Business logic (pembayaran, generate laporan, workflow) |
| `serializers.py` | Serializer DRF — validasi data API, konversi object ke JSON |

### Template Error

Template error ada di `templates/errors/` dan masih kosong. Isi dengan HTML sesuai kebutuhan. Minimal:

```html
<!-- templates/errors/404.html -->
<h1>404 - Halaman Tidak Ditemukan</h1>
<p>Maaf, halaman yang Anda cari tidak ada.</p>
```

---

## Mengelola Dependency

### Menambah dependency

```bash
uv add <package>              # Semua environment
uv add --group dev <package>  # Development saja
uv add --group prod <package> # Production saja
```

### Update dependency

```bash
uv sync --upgrade              # Update semua
uv add django                  # Versi terbaru
uv add "django>=6.0.7"        # Pin minimal versi
```

### Hapus dependency

```bash
uv remove <package>
uv remove --group dev <package>
```

### Lihat dependency

```bash
uv pip list
uv outdated                   # Lihat yang bisa diupdate
```

> **Catatan:** File `uv.lock` wajib di-commit agar versi dependency konsisten di semua environment (lokal, staging, production).

---

## Konfigurasi (`base.py`)

```python
from pathlib import Path
from decouple import Csv, config as env

BASE_DIR = Path(__file__).resolve().parents[2]

SECRET_KEY = env("SECRET_KEY")
DEBUG = False
ALLOWED_HOSTS = env("ALLOWED_HOSTS", cast=Csv())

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

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "id-id"
TIME_ZONE = "Asia/Jakarta"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
MEDIA_URL = "/media/"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
AUTH_USER_MODEL = "users.User"
```

---

## Referensi

- [Dokumentasi Django](https://docs.djangoproject.com/)
- [Dokumentasi UV](https://docs.astral.sh/uv/)
- [HackSoft Django Styleguide](https://github.com/HackSoftware/Django-Styleguide)
