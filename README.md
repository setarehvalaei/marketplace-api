
# Marketplace API

A RESTful backend API for a multi-vendor marketplace built with FastAPI and PostgreSQL.

## Features

- Product management
- Vendor management
- Best-selling products
- Popular vendors
- Shopping cart management
- Add, update, and remove cart items
- Order checkout
- Stock validation
- Automatic API testing
- PostgreSQL database integration

## Technologies

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Psycopg
- Pydantic
- Pytest
- HTTPX
- Uvicorn

## Project Structure

```text
Marketplace/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── models/
│   ├── repositories/
│   ├── schemas/
│   └── services/
│
├── tests/
├── load_tests/
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/setarehvalaei/marketplace-api.git
cd marketplace-api
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=marketplace_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Replace `your_password` with your PostgreSQL password.

## Database Setup

Create the PostgreSQL database, then initialize the tables:

```bash
python -c "from app.db.database import create_tables; create_tables()"
```

Insert initial data:

```bash
python -m app.db.seed
```

## Run the Application

```bash
python -m uvicorn app.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

## Run Tests

```bash
python -m pytest -v
```

## License

This project was developed for educational and learning purposes.
