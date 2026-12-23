# StockRoom: Inventory Management System

    python -m venv venv
    venv\Scripts\activate        # Linux/macOS: source venv/bin/activate
    pip install -r requirements.txt
    python manage.py migrate     # creates the database with 4 sample products
    python manage.py runserver

Open http://127.0.0.1:8000/
Optional admin login: python manage.py createsuperuser

Flow: config/urls.py -> inventory/views.py -> Product model / ProductForm -> templates.
Low Stock means a quantity from 1 to 10.
