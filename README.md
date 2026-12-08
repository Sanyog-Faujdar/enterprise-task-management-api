# Banking Management API

A backend banking application built with **FastAPI, Python, PostgreSQL and SQLAlchemy**. It provides secure authentication, customer onboarding, account management, and banking transactions through REST APIs.

## Overview

The Banking Management API demonstrates backend engineering concepts used in financial applications, including authentication, role-based access control, relational database design, transaction management, and database migrations.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM and database operations |
| Alembic | Database migrations |
| JWT | Authentication |
| Argon2 | Password hashing |
| Pytest | Automated testing |
| Docker | Containerization |
| Swagger / OpenAPI | API documentation |

## Features

### Authentication and Authorization
- User registration and login
- JWT-based authentication
- Secure password hashing
- Role-based access control
- Protected API endpoints

### Customer Management
- Customer profile creation and updates
- Customer information management
- KYC information and verification workflow

### Account Management
- Bank account creation
- Account details and balance retrieval
- Account status management
- Account statements and PDF statements

### Banking Transactions
- Deposits
- Withdrawals
- Account-to-account transfers
- Transaction history
- Transaction validation and balance checks
- Transaction integrity and idempotency protections

### Reporting
- Monthly transaction reports
- Account activity reports

### Database Management
- PostgreSQL integration
- SQLAlchemy models and relationships
- Alembic schema migrations
- Database constraints and transaction handling

## Architecture

The application follows a modular backend structure.

```text
banking-management-api/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   └── main.py
│
├── migration/
├── tests/
├── frontend/
├── alembic.ini
├── requirements.txt
├── Dockerfile
├── .env.example
└── README.md
```

Adjust this tree to match the actual directories in your repository.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Sanyog-Faujdar/banking-management-api.git

cd banking-management-api
```

### 2. Install dependencies

Using uv:

```bash
uv sync
```

Or using pip:

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file using `.env.example`.

Configure your PostgreSQL connection and application secrets.

Never commit `.env` or expose database credentials.

### 4. Run database migrations

```bash
uv run alembic upgrade head
```

Only run this against a database that has been correctly configured and whose existing schema and migration history have been checked.

### 5. Start the application

```bash
uv run uvicorn app.main:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## Testing

Run the regular automated tests:

```bash
uv run pytest -v tests --ignore=tests/test_transactions_postgres.py
```

Previously recorded regular test result:

- 68 tests passed.
- PostgreSQL-specific concurrency tests are maintained separately.

For the PostgreSQL concurrency tests, configure `BANKING_TEST_DATABASE_URL` to point to a dedicated test database before running:

```bash
uv run pytest -v tests/test_transactions_postgres.py
```

Do not run concurrency tests against a production database.

## Database Verification

For a database-backed demonstration, document the actual results of:

- Alembic migration history and current revision
- Database table creation
- Customer registration and KYC workflow
- Account creation
- Deposit, withdrawal and transfer operations
- Account balance verification
- Transaction ledger verification
- PostgreSQL concurrency tests

Add screenshots or terminal output after you have independently verified each result.

## Security Considerations

- JWT-protected endpoints
- Password hashing
- Role-based authorization
- Database constraints
- Transaction integrity
- Environment-based configuration

This project is intended as an educational backend engineering demonstration, not a production banking system.

## Author

**Sanyog Faujdar**

- GitHub: https://github.com/Sanyog-Faujdar
- LinkedIn: https://www.linkedin.com/in/sanyog-faujdar/
- LeetCode: https://leetcode.com/u/SANYOGsingh/
