PY=python
PIP=pip

.PHONY: setup run migrate makemigrations superuser freeze lint

setup:
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

run:
	$(PY) manage.py runserver 0.0.0.0:8000

migrate:
	$(PY) manage.py migrate

makemigrations:
	$(PY) manage.py makemigrations

superuser:
	$(PY) manage.py createsuperuser

freeze:
	$(PIP) freeze > requirements.txt
