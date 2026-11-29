# Job Application Portal (Django)

A Django web app where candidates submit a job application: name, email, available start date and current occupation. Each submission is validated, saved to the database, confirmed by email to the applicant and reviewable by recruiters in the Django admin.

## Features

- **Application form** with server-side validation (Django `ModelForm`) and clear error messages
- **Confirmation email** to the applicant. Emails print to the console in development, and SMTP is configurable through environment variables
- **Success message**, using the Post/Redirect/Get pattern so refreshing the page doesn't resubmit
- **Recruiter admin** with search, filtering by date and sorting
- **Resilient email**: the application is still saved if email delivery fails, and the error is logged
- **Tests** for the form page, a valid submission (saved, emailed, redirected) and invalid input

## Tech stack

Python · Django 5.2 · SQLite · Bootstrap 5

## Getting started

```bash
git clone https://github.com/MajdEdlbi/Python-django.git
cd Python-django
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Application form: http://127.0.0.1:8000/
- Admin (view applications): http://127.0.0.1:8000/admin/

## Configuration

All settings come from environment variables. See `.env.example`.

| Variable | Default | Purpose |
|---|---|---|
| `DJANGO_SECRET_KEY` | dev-only key | Required when debug is off |
| `DJANGO_DEBUG` | `True` | Set to `False` in production |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma-separated host names |
| `DJANGO_EMAIL_BACKEND` | console backend | Use the SMTP backend for real emails |
| `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` | – | SMTP credentials |

## Running tests

```bash
python manage.py test
```
