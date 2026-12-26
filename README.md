# Django Sample Tracker

A small starter project for learning Django: it tracks lab samples grouped by project.
Work in progress.

## What works now

- `Project` and `Sample` models, managed in the Django admin
- A page listing all samples
- A REST API at `/api/samples/` (anyone can read, login needed to write)
- Tests, run by GitHub Actions on every push

## Run it

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the list and http://127.0.0.1:8000/admin/ to add samples.

Run the tests with `python manage.py test`.

## Next steps

- [ ] Switch from SQLite to PostgreSQL
- [ ] Add a form to create and edit samples
- [ ] Filter samples by status and project
- [ ] Upload files to S3 storage
- [ ] Run a background job with Celery
