# Django Modern Structure with UV

Template project Django menggunakan UV, mengikuti best practice industri.

**Django** — Python 3.14+ — PostgreSQL — UV

---

## Daftar Isi

1. [Menggunakan Template Ini](#menggunakan-template-ini)
2. [Struktur Project](#struktur-project)
3. [Penjelasan Arsitektur](#penjelasan-arsitektur)
4. [Cara Memulai Dari Awal](#cara-memulai-dari-awal)
5. [Mengelola Dependency](#mengelola-dependency)

---

## Menggunakan Template Ini

```bash
git clone https://github.com/ridhoprabwo/django-modern-structure-with-uv.git
cd django-modern-structure-with-uv
rm -rf .git
git init

uv venv
source .venv/bin/activate
uv sync --group dev

cp .env.example .env
# Edit .env — isi SECRET_KEY, DB_NAME, DB_USER, DB_PASSWORD

uv run manage.py migrate
uv run manage.py createsuperuser
uv run manage.py runserver
```

---

## Struktur Project

```
.
├── apps/
│   ├── core/              # App inti (error handlers, base models)
│   │   ├── views.py       # custom_404, custom_500, custom_403
│   │   ├── templatetags/
│   │   └── management/commands/
│   └── users/             # Manajemen user
│       ├── models.py      # Custom User (AbstractUser)
│       ├── admin.py
│       ├── selectors.py   # Query reusable
│       ├── services.py    # Business logic
│       ├── serializers.py # DRF (nanti)
│       ├── urls/
│       │   ├── web.py     # Routing halaman
│       │   └── api.py     # Routing API
│       └── tests/
├── common/                # exceptions, mixins, pagination, permissions
├── config/
│   ├── urls/              # ROOT_URLCONF — package, bukan file
│   │   ├── __init__.py    # Entry point routing
│   │   ├── web.py         # Kumpulan URL web semua app
│   │   └── api.py         # Kumpulan URL API semua app
│   └── settings/
│       ├── base.py        # Setting dasar
│       ├── development.py # Lokal
│       ├── production.py  # Server
│       └── test.py
├── infrastructure/        # Email, storage, payment
├── scripts/
├── static/
├── templates/errors/      # 404.html, 500.html, 403.html
├── .env.example
└── uv.lock
```

---

## Penjelasan Arsitektur

### Alur Routing

```
Request → config/urls/__init__.py
                ├── /admin/    → Django Admin
                ├── /          → config/urls/web.py → apps/*/urls/web.py
                └── /api/      → config/urls/api.py → apps/*/urls/api.py
```

### Settings per Environment

`ROOT_URLCONF` di `base.py` mengarah ke `config.urls` — yaitu package `config/urls/` (`__init__.py`).

| File | Fungsi |
|---|---|
| `base.py` | Setting bersama (shared) |
| `development.py` | `from .base import *` + DEBUG=True, PostgreSQL |
| `production.py` | `from .base import *` + DEBUG=False, security headers |
| `test.py` | Setting testing (SQLite) |

Ganti environment via `.env`:
```text
SETTINGS_MODULE=config.settings.development   # Lokal
SETTINGS_MODULE=config.settings.production    # Server
```

### Custom User Model

Wajib dibuat **sebelum migrasi pertama** ([best practice Django](https://docs.djangoproject.com/en/stable/topics/auth/customizing/)).

```python
# apps/users/models.py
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
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    pass
```

### Error Handler

```python
# apps/core/views.py
def custom_404(request, exception):
    return render(request, "errors/404.html", status=404)

def custom_500(request):
    return render(request, "errors/500.html", status=500)

def custom_403(request, exception):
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
| `selectors.py` | Query database — pisahkan dari view |
| `services.py` | Business logic kompleks |
| `serializers.py` | DRF serializer (validasi, konversi) |

---

## Cara Memulai Dari Awal

Langkah-langkah berikut untuk membuat project seperti ini dari nol.

### 1. Install UV

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv --version
```

### 2. Inisialisasi Project

```bash
mkdir django-project
cd django-project

uv init
rm main.py
```

### 3. Virtual Environment & Dependencies

```bash
uv venv
source .venv/bin/activate

uv add django python-decouple
uv add --group dev psycopg2-binary
uv add --group prod psycopg2
```

### 4. Buat Project Django

```bash
uv run django-admin startproject config .
```

### 5. Restruktur Folder

```bash
# Settings per environment
mkdir -p config/settings
touch config/settings/__init__.py
mv config/settings.py config/settings/base.py
touch config/settings/development.py
touch config/settings/production.py
touch config/settings/test.py

# Ubah urls.py jadi package (ROOT_URLCONF)
mkdir config/urls
mv config/urls.py config/urls/__init__.py
touch config/urls/web.py config/urls/api.py
```

### 6. Buat Folder Pendukung

```bash
mkdir apps common infrastructure scripts static templates templates/errors
touch apps/__init__.py common/__init__.py infrastructure/__init__.py
touch templates/errors/404.html templates/errors/500.html templates/errors/403.html
touch static/.gitkeep docs/.gitkeep
```

### 7. Buat App Users

```bash
uv run manage.py startapp users apps/users
mkdir -p apps/users/urls apps/users/tests
touch apps/users/urls/__init__.py apps/users/urls/web.py apps/users/urls/api.py
touch apps/users/tests/__init__.py
touch apps/users/selectors.py apps/users/serializers.py apps/users/services.py
```

### 8. Buat App Core

```bash
uv run manage.py startapp core apps/core
mkdir -p apps/core/templatetags
touch apps/core/templatetags/__init__.py
```

### 9. Konfigurasi `apps.py`

**`apps/users/apps.py`:**
```python
class UsersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.users"
    label = "users"
    verbose_name = "Authentication and Authorization"
```

**`apps/core/apps.py`:**
```python
class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.core"
```

### 10. Konfigurasi `.env`

```bash
touch .env .env.example
```

Isi `.env`:
```text
SETTINGS_MODULE=config.settings.development
SECRET_KEY=generate_nanti
ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=nama_database
DB_USER=user_database
DB_PASSWORD=password_database
DB_HOST=127.0.0.1
DB_PORT=5432
```

### 11. Salin File Konfigurasi

Salin konten dari file berikut di template ini ke project kamu:

| File | Isi |
|---|---|
| `config/settings/base.py` | Setting dasar (lihat di repo ini) |
| `config/settings/development.py` | Setting lokal |
| `config/settings/production.py` | Setting server |
| `config/urls/__init__.py` | ROOT_URLCONF entry point |
| `config/urls/web.py` | Routing web |
| `config/urls/api.py` | Routing API |
| `manage.py` | CLI dengan env var |
| `config/wsgi.py` | WSGI dengan decouple |
| `config/asgi.py` | ASGI dengan decouple |
| `apps/users/models.py` | Custom User Model |
| `apps/users/admin.py` | UserAdmin |
| `apps/core/views.py` | Error handlers |

### 12. Generate Secret Key & Migrasi

```bash
uv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
# Salin ke SECRET_KEY di .env

uv run manage.py makemigrations
uv run manage.py migrate
uv run manage.py createsuperuser
```

### 13. Verifikasi

```bash
uv run manage.py check
uv run manage.py runserver
```

Buka `http://127.0.0.1:8000/admin/`.

---

## Mengelola Dependency

| Perintah | Fungsi |
|---|---|
| `uv add <package>` | Tambah dependency |
| `uv add --group dev <package>` | Dev dependency |
| `uv add --group prod <package>` | Prod dependency |
| `uv remove <package>` | Hapus dependency |
| `uv sync --upgrade` | Update semua |
| `uv outdated` | Lihat package usang |
| `uv pip list` | Lihat semua terinstall |

> **Catatan:** `uv.lock` wajib di-commit agar versi dependency konsisten.

---

## Referensi

- [Dokumentasi Django](https://docs.djangoproject.com/)
- [Dokumentasi UV](https://docs.astral.sh/uv/)
- [HackSoft Django Styleguide](https://github.com/HackSoftware/Django-Styleguide)
