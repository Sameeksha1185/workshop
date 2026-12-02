#!/usr/bin/env bash
# Makes a clean series of Git commits for this project.
# Run it from inside the project folder with your virtual environment active:
#     bash git_commits.sh
# It pauses before each commit so you can read what is being added.

set -e

step() {
    message="$1"
    shift
    git add "$@"
    echo ""
    echo "Commit: $message"
    read -r -p "Press Enter to commit (Ctrl+C to stop)... "
    git commit -m "$message"
}

git init
git branch -M main

step "Initial Django project with settings and .gitignore" \
    manage.py requirements.txt .gitignore workshop_portal/

step "Add accounts and workshops apps with models" \
    workshops/__init__.py workshops/apps.py workshops/models.py \
    accounts/__init__.py accounts/apps.py accounts/models.py accounts/validators.py \
    workshops/migrations/__init__.py accounts/migrations/__init__.py

python manage.py makemigrations accounts workshops
step "Add database migrations" workshops/migrations accounts/migrations

step "Add base template and navy/cyan CSS theme" \
    templates/base.html templates/404.html templates/_form_fields.html static/css/

step "Add workshop CRUD views, urls and templates" \
    workshops/views.py workshops/urls.py templates/home.html templates/workshop_list.html \
    templates/workshop_detail.html templates/workshop_form.html \
    templates/workshop_confirm_delete.html templates/_workshop_card.html

step "Add workshop form with validation rules and JavaScript checks" \
    workshops/forms.py static/js/

step "Add signup, login and logout" \
    accounts/forms.py accounts/views.py accounts/urls.py \
    templates/accounts/signup.html templates/accounts/login.html

step "Add profile photo upload, replace and validation" \
    templates/accounts/profile.html media/

step "Add pagination to the workshop list" \
    templates/_pagination.html

step "Register models in Django admin" \
    workshops/admin.py accounts/admin.py

step "Add sample data command for testing" \
    workshops/management/

step "Add deployment files" \
    build.sh DEPLOY.md

step "Add README" \
    README.md

git add -A
git diff --cached --quiet || git commit -m "Final cleanup"

echo ""
echo "Done. Now connect GitHub:"
echo "  git remote add origin https://github.com/YOUR-USERNAME/workshop_portal.git"
echo "  git push -u origin main"
