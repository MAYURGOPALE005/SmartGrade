# SmartGrade

Django + MySQL student marks and grade management system.

## Features
- Student create, list, update and delete
- Subject create, list and delete
- Add/update marks with maximum-mark validation
- Automatic total, percentage, grade and pass/fail result
- Django admin interface
- Bootstrap responsive interface
- WhiteNoise static-file serving and Gunicorn production entry point

## Local setup (Windows PowerShell)
1. `python -m venv venv`
2. `.\venv\Scripts\Activate`
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and update settings if needed.
5. `python manage.py migrate`
6. `python manage.py createsuperuser`
7. `python manage.py runserver`

Student accounts use their roll number as both login name and password. A student
can sign in at `/student/login/` and view their own result at `/student/dashboard/`.
When a student is created or edited, SmartGrade creates or updates this account.
The initial data migration creates accounts for existing students.

By default, local development uses SQLite so you can start immediately. To use local MySQL, set `DB_ENGINE=mysql` in `.env` and fill in DB_NAME, DB_USER, DB_PASSWORD, DB_HOST and DB_PORT.

## Railway deployment
- Push this project to GitHub.
- Create a Railway project and deploy the GitHub repository.
- Add a MySQL service.
- In the Django service Variables, set:
  - `DEBUG=False`
  - `SECRET_KEY` to a long random secret
  - `ALLOWED_HOSTS` to your Railway domain (hostname only, no https://)
  - `DB_ENGINE=mysql`
  - `DB_NAME=${{MySQL.MYSQLDATABASE}}`
  - `DB_USER=${{MySQL.MYSQLUSER}}`
  - `DB_PASSWORD=${{MySQL.MYSQLPASSWORD}}`
  - `DB_HOST=${{MySQL.MYSQLHOST}}`
  - `DB_PORT=${{MySQL.MYSQLPORT}}`
- Replace `MySQL` in the variable references with the exact Railway MySQL service name if it differs.
- Set the service start command to:
  `python manage.py migrate && python manage.py collectstatic --noinput && gunicorn config.wsgi:application`
- Generate a public domain in Railway Networking.
- Create an admin user from the Railway service shell:
  `python manage.py createsuperuser`

## Notes
- Do not commit `.env`.
- Use a unique production SECRET_KEY.
- Back up your production database.
- This starter project does not include public user authentication; protect access or add login permissions before using it with real student records.
