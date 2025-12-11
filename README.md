# Shopsphere

Shopsphere is a functional E-commerce platform built with Django. It features product browsing, user authentication, shopping cart management, and a delivery tracking system.

## Features

-   **User Authentication**: Secure login and registration system.
-   **Product Catalog**: Browse products by category, search by name or description.
-   **Shopping Cart**: Add items to cart, view total price, and manage quantities.
-   **Delivery System**: Place orders and track delivery details.
-   **Responsive Design**: distinct styles for authentication and main application areas.

## Tech Stack

-   **Backend**: Django 5.2.8
-   **Database**: SQLite (default)
-   **Frontend**: HTML, CSS (Vanilla)
-   **Python**: 3.x

## Installation & Setup

1.  **Clone the repository**
    ```bash
    git clone https://github.com/JoHN-MTHW/shopsphere.git
    cd shopsphere
    ```

2.  **Create and activate a virtual environment**
    ```bash
    # Windows
    python -m venv env
    .\env\Scripts\activate

    # Linux/Mac
    python3 -m venv env
    source env/bin/activate
    ```

3.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Apply migrations**
    ```bash
    python manage.py migrate
    ```

5.  **Run the server**
    ```bash
    python manage.py runserver
    ```

    Access the application at `http://127.0.0.1:8000/`.

## Configuration

-   **Environment Variables**:
    -   `DEBUG`: Set to `True` for development, `False` for production.
    -   `SECRET_KEY`: Set your own secret key in production.

## Project Structure

-   `auth_/`: User authentication handling.
-   `base/`: Core functionality (products, cart, home).
-   `delivery/`: Delivery and order management.
-   `static/`: CSS, images, and other static assets.
-   `templates/`: Global templates (`main.html`, `nav.html`).
