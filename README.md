# E-Shop API

> **Live demo:** <https://momen-demo-eshop.vercel.app>
>
> Demo login - Email: `demo@demo.com` | Password: `Demo1234!`
>
> Seeded with realistic data so every page has something to show.



A Django REST Framework backend for an online store, with many store modules exposed under `/api/v1/`.

## What is in the code

- Products, categories, cart (view, add, update, remove), checkout and orders
- Reviews, ratings, returns, loyalty, membership, shipping methods, currencies, support tickets, FAQs, blog, ads, notifications, recommendations, analytics, reports and dashboard modules
- JWT authentication (Simple JWT) with login and registration through dj-rest-auth and django-allauth
- OpenAPI schema and Swagger UI (drf-spectacular)
- PostgreSQL database

Routes exist for each module. Only the setup below was checked; module behavior was not tested.

## What is interesting here

- Money is `Decimal` end to end, so cart totals do not drift the way floats do.
- Every cart mutation is scoped to the owner's cart, so one user cannot edit another user's items.
- The routes are described by an OpenAPI schema (drf-spectacular), so Swagger UI documents the same endpoints the code serves.

## Tech stack

Python, Django, Django REST Framework, Simple JWT, dj-rest-auth, django-allauth, drf-spectacular, PostgreSQL.

## Setup

Requirements: Python 3.10+ and PostgreSQL. The repository has no `requirements.txt`.

1. Clone and install:

```bash
git clone https://github.com/Momen-elagamy/eshop.git
cd eshop
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install django djangorestframework djangorestframework-simplejwt dj-rest-auth django-allauth drf-spectacular django-filter psycopg2-binary requests pillow
```

2. Configure the database **before migrating**. `ecommerce/settings.py` uses PostgreSQL database `eshop`, user `postgres`, host `localhost`, port `5432`, with a development password written in the file. Create the database and set your own password in `DATABASES`. No environment variables are read.

3. Migrate and run:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

`SECRET_KEY` and `DEBUG = True` are development values in `settings.py`; change them before any deployment.

## Routes

- `/api/v1/product/`, `/category/`, `/cart/`, `/checkout/`, `/order/`, and the other modules above
- `/api/auth/` (login) and `/api/auth/registration/`
- `/swagger/` and `/schema/` (API docs)

## Tests

Test files exist in some apps but contain no test cases, so `python manage.py test` runs 0 tests.

## Verification note

Setup below was checked in a clean Python 3.10 virtual environment with `manage.py check` and `migrate`, using a temporary in-memory SQLite database in place of PostgreSQL. A real PostgreSQL server was not available, so the PostgreSQL steps were not run.
