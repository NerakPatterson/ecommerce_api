# 🛒 ECommerce API

A modular Flask REST API for managing users, products, and orders — built with SQLAlchemy, Marshmallow, and MySQL. Supports full CRUD operations and many-to-many relationships between orders and products.

## Features

- Create and manage users, products, and orders
- Link and unlink products to orders
- Retrieve orders by user and view products per order
- Modular route architecture with Blueprints
- Marshmallow validation and serialization
- MySQL database integration

## Project Structure
ecommerce_api/ ├── app.py ├── models.py ├── schemas.py ├── .env ├── requirements.txt ├── routes/ │ ├── users.py │ ├── products.py │ ├── orders.py │ └── init.py └── postman_collection.json


##  Setup Instructions

1. Clone the repo and navigate to the project folder
2. Create a virtual environment (optional but recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
3. Install dependencies
    ```bash
    pip install -r requirements.txt
4. Configure your .env file with MySQL credentials
    DB_URI=mysql+mysqlconnector://root:<your_password>@localhost/ecommerce_db
5. Run the app
```bash
    python app.py
API Endpoints
User Endpoints
POST /users: Create a new user

GET /users: Get all users

GET /users/<id>: Get a user by ID

PUT /users/<id>: Update a user

DELETE /users/<id>: Delete a user

Product Endpoints
POST /products: Create a new product

GET /products: Get all products

GET /products/<id>: Get a product by ID

PUT /products/<id>: Update a product

DELETE /products/<id>: Delete a product

Order Endpoints
POST /orders: Create a new order (requires user_id)

PUT /orders/<order_id>/add_product/<product_id>: Add a product to an order

DELETE /orders/<order_id>/remove_product/<product_id>: Remove a product from an order

GET /orders/user/<user_id>: Get all orders for a user

GET /orders/<order_id>/products: Get all products for an order

Postman Collection
Use the included postman_collection.json to test endpoints. Import it into Postman and run requests against your local server (http://127.0.0.1:5000).