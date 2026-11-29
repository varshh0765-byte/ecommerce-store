# MiniShop: Simple E-commerce Store (Django)

# MiniShop: E-commerce Store

A simple online store where users can browse products, add them to a cart and place orders.

Built as part of my internship tasks.

## Features

- Product listing page with 6 sample products
- Product details page
- Shopping cart (add and remove items, running total)
- Order processing: checkout with delivery address
- Order history for each logged-in user
- User registration, login and logout

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Django (Python) |
| Database | SQLite |
| Authentication | Django built-in auth (register, login, logout) |

## Database Design

- **Product**: name, description, price, emoji image
- **Order**: user, delivery address, total, date
- **OrderItem**: order, product, quantity, price
- **User**: Django's built-in user table

## Project Structure

```
ecommerce-store/
|-- manage.py
|-- requirements.txt
|-- shop/        (project settings and main URLs)
|-- store/       (models, views, URLs, seed command)
`-- templates/   (HTML pages)
```

## How to Run

```
pip install -r requirements.txt
python manage.py makemigrations store
python manage.py migrate
python manage.py seed
python manage.py runserver
```

The app starts on port 8000. In GitHub Codespaces, click **Open in Browser** when the pop-up appears.

## Screenshots

**Home page with product listing**

![Home page with product listing](screenshots/1-home.png)

**Product details page**

![Product details page](screenshots/2-details.png)

**Shopping cart**

![Shopping cart](screenshots/3-cart.png)

**Checkout**

![Checkout](screenshots/4-checkout.png)

**My Orders page**

![My Orders page](screenshots/5-orders.png)

**Registration page**

![Registration page](screenshots/6-register.png)

## What I Learned

- Building a full-stack web app with Django (models, views, templates, URLs).
- Designing a relational database and connecting it to the app.
- Implementing user authentication and protecting pages that need login.
- Running and testing a project in GitHub Codespaces and publishing it on GitHub.

