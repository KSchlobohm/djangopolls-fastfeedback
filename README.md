# Django Polls Fast Feedback on Python

A minimal Django Polls app for testing the Python X -> Y transformation canvas.
It has Question and Choice models, SQLite, and a server-rendered poll index.
There is no voting or detail/results flow.

**Unsupported legacy test baseline:** Python **3.10** and Django **3.2 LTS** are
out of support. They are kept deliberately for upgrade demonstrations, not as
production recommendations. A typical upgrade goal is Django **5.2 LTS** on
Python **3.13**.

## Run locally

Install **Python 3.10**, including pip and SQLite support. The `.python-version`
file records the starting interpreter version; `requirements.txt` restricts
Django to the 3.2 series. Django is the only direct dependency; pip installs its
required dependencies too.

From the repository root, create and activate a virtual environment.

Windows PowerShell:

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```sh
python3.10 -m venv .venv
source .venv/bin/activate
```

Then, on any platform:

```text
python --version
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/polls/>. A fresh database shows
`No polls are available.` The index shows up to five published questions, newest
first, and hides future questions. No data is seeded. The root URL has no page.

The generated Django development settings use a public, test-only key and
`DEBUG = True`. Run locally only; do not deploy this baseline.

## Test

With the same Python 3.10 environment active:

```text
python manage.py test
```

Tests create their own temporary database; no running server or prior migration
command is needed. They cover empty state, future-question filtering, and the
five-question limit and ordering.

Optional consistency checks:

```text
python manage.py check
python manage.py makemigrations --check --dry-run
```

## Canvas test baseline

Open this repository in an isolated Copilot app workspace. In the Python X -> Y
canvas, use **Readiness > Check**, **Plan**, and **Start Step** to exercise the
workflow. This is a quick tooling baseline, not representative migration logic.

Readiness > Check generates `docs/python-x-to-y/readiness.md`, covering the
interpreter and dependencies, support status, test evidence, and connections.
That report is not pre-populated here. The sample needs no external services,
credentials, or connections.

## License and attribution

Adapted from the official [Django 3.2 tutorial, "Writing your first Django app"](
https://docs.djangoproject.com/en/3.2/intro/tutorial01/), especially its
[models](https://docs.djangoproject.com/en/3.2/intro/tutorial02/),
[views](https://docs.djangoproject.com/en/3.2/intro/tutorial03/), and
[tests](https://docs.djangoproject.com/en/3.2/intro/tutorial05/).
The scaffold was generated with Django 3.2.25.

[BSD 3-Clause](LICENSE), including the Django copyright notice and disclaimer.
