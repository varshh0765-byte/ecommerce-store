# MiniShop: Simple E-commerce Store (Django)

Features: product listing, product details page, shopping cart, order processing, user registration/login, SQLite database.

## Run
```
pip install -r requirements.txt
python manage.py makemigrations store
python manage.py migrate
python manage.py seed
python manage.py runserver
```
After running the command above, the app opens on port 8000 (http://127.0.0.1:8000 on a local machine).
Admin panel: /admin (create admin with `python manage.py createsuperuser`).

Tech: HTML, CSS, JavaScript, Django (Python), SQLite.
