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
│   └── .gitkeep
│
├── infrastructure/                        # Integrasi layanan eksternal
│   ├── email/                             # Email service
│   ├── storage/                           # File storage (S3, dll)
│   └── payment/                           # Payment gateway
│
├── scripts/                               # Script bantuan
├── static/                                # File statis (CSS, JS, images)
│   └── .gitkeep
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

### 6. Restruktur Folder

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
mkdir apps common infrastructure scripts static templates templates/errors
touch apps/__init__.py common/__init__.py infrastructure/__init__.py
touch templates/errors/404.html templates/errors/500.html templates/errors/403.html
touch static/.gitkeep docs/.gitkeep
```

Penjelasan folder:
- `apps/` — Semua app Django (core, users, dan app lainnya)
- `common/` — Kode yang dipakai bersama (exceptions, mixins, permissions)
- `infrastructure/` — Integrasi layanan eksternal (email, storage, payment)
- `scripts/` — Script bantuan (backup, seed data, deploy)
- `static/` — File statis (CSS, JavaScript, images)
- `templates/errors/` — Template halaman error custom

### 7. Buat App Users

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

### 8. Buat App Core

App `core` adalah app inti yang menyimpan base models, custom error handlers, site-wide configuration, dan utility yang membutuhkan model atau migration.

```bash
uv run manage.py startapp core apps/core
mkdir -p apps/core/templatetags
touch apps/core/templatetags/__init__.py
```

### 9. Update `apps.py`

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

### 10. Konfigurasi Environment Variables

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
EMAIL_PASSWORD=app_password_email_anda
EMAIL_USE_TLS=True
```

### 11. Salin File Konfigurasi

Setelah struktur folder siap, salin konten file konfigurasi dari template ini ke project kamu.

**File yang perlu disalin:**

| File | Deskripsi | Link |
|---|---|---|
| `config/settings/base.py` | Setting dasar (shared) | [Lihat File](#) |
| `config/settings/development.py` | Setting development | [Lihat File](#) |
| `config/settings/production.py` | Setting production | [Lihat File](#) |
| `config/urls/__init__.py` | Entry point routing | [Lihat File](#) |
| `config/urls/web.py` | Routing web | [Lihat File](#) |
| `config/urls/api.py` | Routing API | [Lihat File](#) |
| `manage.py` | CLI Django dengan dukungan .env | [Lihat File](#) |
| `config/wsgi.py` | WSGI dengan decouple | [Lihat File](#) |
| `config/asgi.py` | ASGI dengan decouple | [Lihat File](#) |
| `apps/users/models.py` | Custom User Model | [Lihat File](#) |
| `apps/users/admin.py` | UserAdmin | [Lihat File](#) |
| `apps/core/views.py` | Error handlers | [Lihat File](#) |

> Semua file di atas bisa dilihat langsung di repository ini.

### 12. Generate Secret Key & Migrasi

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

### 13. Verifikasi Project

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

# Lihat package yang bisa diupdate
uv outdated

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
