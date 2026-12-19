
# Marketplace API - Technical Documentation

## 1. Project Overview

Marketplace API is a multi-vendor marketplace backend built with Python and FastAPI.

The system provides REST API endpoints for managing products, vendors, shopping carts, and customer orders.

## 2. Technology Stack

- **Python:** Main programming language
- **FastAPI:** REST API framework
- **SQLAlchemy:** Database ORM
- **PostgreSQL:** Relational database
- **Psycopg:** PostgreSQL database driver
- **Pydantic:** Data validation
- **Pytest:** Automated testing
- **Locust:** Load testing
- **Uvicorn:** ASGI server

## 3. Project Structure

```text
Marketplace/
├── src/
│   └── app/
│       ├── api/
│       │   └── v1/
│       │       └── endpoints/
│       ├── core/
│       ├── db/
│       ├── models/
│       ├── repositories/
│       ├── schemas/
│       ├── services/
│       └── main.py
├── tests/
│   ├── load/
│   │   ├── locust.conf
│   │   └── locustfile.py
│   ├── conftest.py
│   └── test_api.py
├── docs/
│   ├── reports/
│   └── technical_documentation.md
├── .env
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## 4. Application Architecture

The project follows a layered architecture.

### API Layer
Handles HTTP requests and responses. Endpoints are organized by resource.

### Service Layer
Contains business logic and coordinates operations between API endpoints and data access.

### Repository Layer
Responsible for data access operations.

### Model Layer
Defines database entities using SQLAlchemy.

### Schema Layer
Defines request and response data structures and validation rules using Pydantic.

### Database Layer
Manages database connections, sessions, and table creation.

## 5. Database

The application uses PostgreSQL as its relational database.

The database currently contains five main tables:

- Products
- Vendors
- Cart Items
- Orders
- Order Items

SQLAlchemy is used to communicate with the database.

## 6. API Endpoints

### Products

| Method | Endpoint | Description |
|---|---|---|
| GET | `/products/` | Get all products |
| GET | `/products/best-selling` | Get best-selling products |
| GET | `/products/{product_id}` | Get a product by ID |

### Vendors

| Method | Endpoint | Description |
|---|---|---|
| GET | `/vendors/` | Get all vendors |
| GET | `/vendors/popular` | Get popular vendors |
| GET | `/vendors/{vendor_id}/products` | Get products of a vendor |

### Cart

| Method | Endpoint | Description |
|---|---|---|
| GET | `/cart/` | Get cart items |
| POST | `/cart/items` | Add an item to the cart |
| PATCH | `/cart/items/{item_id}` | Update cart item quantity |
| DELETE | `/cart/items/{item_id}` | Remove an item from the cart |

### Orders

| Method | Endpoint | Description |
|---|---|---|
| POST | `/orders/` | Create an order through checkout |
| GET | `/orders/` | Get orders |
| GET | `/orders/{order_id}` | Get an order by ID |

## 7. Testing

Automated API tests are implemented using Pytest.

The test suite uses a separate PostgreSQL test database to avoid modifying the main application data.

Run tests with:

```bash
python -m pytest -v
```

## 8. Load Testing

Locust is used to evaluate API performance under simulated user traffic.

Load testing files are located in:

```text
tests/load/
```

Previously generated load test reports are stored in:

```text
docs/reports/
```

Reports are organized by the number of simulated users.

## 9. Configuration and Environment Variables

Database configuration is managed through environment variables stored in the `.env` file.

The `.env` file contains sensitive configuration and must not be committed to version control.

## 10. Running the Application

Install the project and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Start the application:

```bash
python -m uvicorn app.main:app --reload
```

After starting the server, interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```
