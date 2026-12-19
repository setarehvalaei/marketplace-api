# Marketplace API

A multi-vendor marketplace backend built with **Python, FastAPI, and PostgreSQL**.

This project provides REST API endpoints for managing products, vendors, shopping carts, and customer orders.

## Features

- Product management and product search by ID
- Best-selling products
- Vendor management and popular vendors
- Shopping cart operations
- Order creation and retrieval
- PostgreSQL database integration
- Request validation with Pydantic
- Automated API testing with Pytest
- Load testing with Locust

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | REST API framework |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Psycopg | PostgreSQL driver |
| Pydantic | Data validation |
| Pytest | Automated testing |
| Locust | Load testing |
| Uvicorn | ASGI server |

## Project Structure

```text
Marketplace/
├── src/
│   └── app/
│       ├── api/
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

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/setarehvalaei/marketplace-api.git
cd marketplace-api
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -e ".[dev]"
```

### 4. Configure environment variables

Create a `.env` file in the project root and configure your PostgreSQL connection:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=marketplace_db
DB_USER=your_username
DB_PASSWORD=your_password
```

Replace the example credentials with your own PostgreSQL settings.

### 5. Initialize the database

Create the database in PostgreSQL, then create the application tables:

```bash
python -c "from app.db.database import create_tables; create_tables()"
```

Insert initial data:

```bash
python -m app.db.seed
```

## Running the Application

Start the development server:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

### Products

| Method | Endpoint | Description |
|---|---|---|
| GET | `/products/` | Retrieve all products |
| GET | `/products/best-selling` | Retrieve best-selling products |
| GET | `/products/{product_id}` | Retrieve a product by ID |

### Vendors

| Method | Endpoint | Description |
|---|---|---|
| GET | `/vendors/` | Retrieve all vendors |
| GET | `/vendors/popular` | Retrieve popular vendors |
| GET | `/vendors/{vendor_id}/products` | Retrieve products of a vendor |

### Cart

| Method | Endpoint | Description |
|---|---|---|
| GET | `/cart/` | Retrieve cart items |
| POST | `/cart/items