# Workshop Portal (Django)

A dark-navy themed portal where students browse workshops, create an account with a
profile photo, and where logged-in users propose, edit and delete workshops.

## Features
- Signup, Login, Logout (Django auth)
- Profile photo upload, view and replace (JPG/PNG/WEBP, max 2 MB)
- Workshop CRUD (Create, Read, Update, Delete) using the Django ORM
- Pagination (5 per page, Previous / Next / page numbers, bad page numbers handled)
- Client-side (JavaScript) and server-side (Django) validation
- Django Admin for workshops and profiles
- External CSS (`static/css/style.css`) and JS (`static/js/validate.js`)

## Run on your computer
```bash
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac / Linux

pip install -r requirements.txt
python manage.py makemigrations accounts workshops
python manage.py migrate
python manage.py createsuperuser
python manage.py add_sample_data     # optional: 12 sample workshops
python manage.py runserver
```
Open http://127.0.0.1:8000/ and the admin at http://127.0.0.1:8000/admin/

## Project map
| Folder / file | What it does |
|---|---|
| `workshop_portal/settings.py` | Project settings (reads secrets from environment variables) |
| `workshops/` | Workshop model, form, views (CRUD + pagination), admin |
| `accounts/` | Profile model, signup / login / logout / profile views, image validator |
| `templates/` | `base.html` plus one template per page |
| `static/css`, `static/js` | Styling and form validation |

## Validation rules
- Title (min 5 chars), speaker name, email, venue and description are required
- Speaker email must be a valid email
- Seat limit must be 1 or more; seats booked cannot exceed the limit
- Start date cannot be in the past (new workshops); end must be after start; max 8 hours
- Profile image: .jpg / .jpeg / .png / .webp only, max 2 MB

## Who can edit?
Anyone can view. Logged-in users can create. Only the owner (or staff) can edit or delete a workshop.

See `DEPLOY.md` for putting the site online.
