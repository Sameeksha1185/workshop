# Deploying Workshop Portal

## 1. Push to GitHub
```bash
git remote add origin https://github.com/YOUR-USERNAME/workshop_portal.git
git push -u origin main
```

## 2. Environment variables used by the project
| Name | Example | Meaning |
|---|---|---|
| `SECRET_KEY` | a long random string | Django secret key (never commit it) |
| `DEBUG` | `False` | Must be `False` on the live site |
| `ALLOWED_HOSTS` | `yourname.pythonanywhere.com` | Your site's domain |
| `CSRF_TRUSTED_ORIGINS` | `https://yourname.pythonanywhere.com` | Needed for forms on https |

Make a secret key with:
`python -c "import secrets; print(secrets.token_urlsafe(50))"`

## 3A. PythonAnywhere (recommended, free)
1. Create an account at pythonanywhere.com, open a **Bash console**.
2. Get the code and install packages:
   ```bash
   git clone https://github.com/YOUR-USERNAME/workshop_portal.git
   cd workshop_portal
   mkvirtualenv wsenv --python=python3.10
   pip install -r requirements.txt
   ```
3. Create the database and static files:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic
   ```
   (Set the environment variables first, or run these with `DEBUG=False` in the same shell.)
4. **Web** tab -> *Add a new web app* -> *Manual configuration* -> Python 3.10.
5. On the Web tab set:
   - Source code: `/home/YOURNAME/workshop_portal`
   - Virtualenv: `/home/YOURNAME/.virtualenvs/wsenv`
   - Static files: URL `/static/` -> `/home/YOURNAME/workshop_portal/staticfiles`
   - Static files: URL `/media/` -> `/home/YOURNAME/workshop_portal/media`
6. Click the *WSGI configuration file* link and replace its content with:
   ```python
   import os, sys
   path = '/home/YOURNAME/workshop_portal'
   if path not in sys.path:
       sys.path.append(path)

   os.environ['DJANGO_SETTINGS_MODULE'] = 'workshop_portal.settings'
   os.environ['SECRET_KEY'] = 'paste-your-long-random-key'
   os.environ['DEBUG'] = 'False'
   os.environ['ALLOWED_HOSTS'] = 'YOURNAME.pythonanywhere.com'
   os.environ['CSRF_TRUSTED_ORIGINS'] = 'https://YOURNAME.pythonanywhere.com'

   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
7. Press **Reload**. Visit `https://YOURNAME.pythonanywhere.com`.

To update later: `git pull`, `python manage.py migrate`, `python manage.py collectstatic`, then Reload.

## 3B. Render (alternative)
- New **Web Service** from your GitHub repo.
- Build command: `./build.sh`  |  Start command: `gunicorn workshop_portal.wsgi`
- Add the 4 environment variables above.
- Free Render disks are temporary: uploaded photos and the SQLite file are lost on redeploy.
  For permanent files add a paid Disk, mount it at `/data`, and set
  `DATABASE_PATH=/data/db.sqlite3` and `MEDIA_ROOT=/data/media`.

## 4. Final checklist
- [ ] Site opens on the live URL with `DEBUG=False`
- [ ] CSS loads (static files OK)
- [ ] Signup with a photo works and the photo shows
- [ ] Create, edit and delete a workshop
- [ ] Pagination works (add more than 5 workshops)
- [ ] `/admin/` login works
