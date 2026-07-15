# Django Modern Structure with UV

Template/boilerplate untuk memulai project Django dengan struktur modern mengikuti standar industri.

## Fitur

- Python 3.14 + UV sebagai package manager
- Django 6.0.6
- Struktur modular `apps/` — pisahkan kode bisnis dari konfigurasi
- Settings terpisah per environment (base, development, production, test)
- Custom User Model (`AUTH_USER_MODEL`) sejak awal
- PostgreSQL — `psycopg2-binary` (dev) / `psycopg2` (prod)
- `python-decouple` + `.env` — secret & config terpisah dari kode
- Routing terpisah web & API (`config/urls/web.py` + `api.py`)
- Error handlers custom (404, 500, 403) siap pakai
- WSGI & ASGI — baca `SETTINGS_MODULE` dari environment variable

## Struktur Project

```
.
├── apps/
│   ├── core/                  # App inti (error handlers, base models)
│   │   ├── views.py           # custom_404, custom_500, custom_403
│   │   ├── apps.py
│   │   ├── management/commands/
│   │   └── migrations/
│   └── users/                 # Manajemen user
│       ├── models.py          # Custom User (AbstractUser)
│       ├── admin.py           # UserAdmin terdaftar
│       ├── apps.py
│       ├── views.py
│       ├── selectors.py       # Query database (reusable)
│       ├── serializers.py     # DRF serializers (nanti)
│       ├── services.py        # Business logic
│       ├── urls/
│       │   ├── web.py         # Routing halaman web
│       │   └── api.py         # Routing endpoint API
│       ├── migrations/
│       └── tests/
├── common/                    # Reusable code (exceptions, mixins, pagination, permissions)
├── config/
│   ├── urls/                  # ROOT_URLCONF (package menggantikan urls.py)
│   │   ├── __init__.py        # Entry point routing
│   │   ├── web.py             # Kumpulan URL web dari semua app
│   │   └── api.py             # Kumpulan URL API dari semua app
│   ├── settings/
│   │   ├── base.py            # Setting dasar (shared)
│   │   ├── development.py     # Setting lokal
│   │   ├── production.py      # Setting server
│   │   └── test.py            # Setting untuk testing
│   ├── wsgi.py
│   └── asgi.py
├── infrastructure/            # Integrasi layanan eksternal (email, storage, payment)
├── scripts/                   # Script bantuan (backup, seed, deploy)
├── static/                    # File statis (CSS, JS, images)
├── templates/
│   ├── errors/                # Template error (404.html, 500.html, 403.html)
├── .env.example
├── .gitignore
├── manage.py
├── pyproject.toml
└── uv.lock
```

## Alur Routing

```
Request → config/urls/__init__.py
                ├── /admin/     → Django Admin
                ├── /           → config/urls/web.py
                │                   └── apps/*/urls/web.py
                └── /api/       → config/urls/api.py
                                    └── apps/*/urls/api.py
```

## Quick Start

```bash
# Clone
git clone https://github.com/ridhoprabwo/django-modern-structure-with-uv.git
cd django-modern-structure-with-uv

# Setup environment
uv venv
uv sync --group dev

# Setup database (PostgreSQL)
cp .env.example .env
# Edit .env — isi SECRET_KEY, DB_NAME, DB_USER, DB_PASSWORD, dll

# Generate secret key
uv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
# Salin hasilnya ke SECRET_KEY di .env

# Migrasi
uv run manage.py migrate

# Buat superuser
uv run manage.py createsuperuser

# Jalankan
uv run manage.py runserver
```

## Alur Routing

**config/urls/__init__.py** adalah ROOT_URLCONF (entry point). Semua request masuk lewat sini:

```python
urlpatterns = [
    path("admin/", admin.site.urls),
    # path("", include("config.urls.web")),      # → config/urls/web.py
    # path("api/", include("config.urls.api")),  # → config/urls/api.py
]
```

File `config/urls/web.py` mengumpulkan URL web dari semua app, `config/urls/api.py` untuk API.

## Catatan Penting

- **.env** tidak di-commit — isi sendiri berdasarkan `.env.example`
- **uv.lock** WAJIB di-commit — menjaga konsistensi dependency
- Custom User Model sudah di-set — jangan diubah setelah migrasi
- Ganti `SECRET_KEY` sebelum production

## Tech Stack

| Tools | Keterangan |
|---|---|
| Python 3.14+ | Runtime |
| UV | Package manager & virtual environment |
| Django 6.0 | Framework |
| python-decouple | Config dari .env |
| PostgreSQL | Database |
| psycopg2-binary | Driver PostgreSQL (development) |
| psycopg2 | Driver PostgreSQL (production) |
