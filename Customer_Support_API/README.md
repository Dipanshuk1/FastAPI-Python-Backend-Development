# 🎫 Customer Support Ticket Management API

A RESTful API built using **FastAPI and PostgreSQL** to manage customer support tickets. This project demonstrates backend development fundamentals, database integration, CRUD operations, input validation, and API testing.

## 🚀 Project Overview

The Customer Support Ticket Management API allows users to create, retrieve, update, delete, filter, and analyze customer support tickets.

This project was developed as part of **Assignment 3: FastAPI & Python Backend Development**.

## 🛠️ Tech Stack

- **Python** – Backend programming language
- **FastAPI** – REST API development framework
- **PostgreSQL** – Relational database
- **SQLAlchemy** – ORM for database operations
- **Pydantic** – Data validation and serialization
- **Uvicorn** – ASGI server
- **Postman** – API testing
- **Pytest** – Automated testing
- **Git & GitHub** – Version control

## ✨ Features

- Create a new support ticket
- Retrieve all support tickets
- Retrieve a ticket by ID
- Update ticket details using PATCH
- Delete a ticket
- Filter tickets by priority and status
- Pagination for ticket retrieval
- Ticket statistics and summary
- Input validation using Pydantic
- PostgreSQL database integration
- Exception handling and logging
- Health check endpoint
- Swagger API documentation
- Automated testing using Pytest

## 📌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/tickets` | Create a new ticket |
| GET | `/tickets` | Retrieve all tickets |
| GET | `/tickets/{id}` | Retrieve a ticket by ID |
| PATCH | `/tickets/{id}` | Update ticket details |
| DELETE | `/tickets/{id}` | Delete a ticket |
| GET | `/tickets/summary` | Retrieve ticket statistics |
| GET | `/health` | Check application health |

## 📂 Project Structure

```text
customer-support-ticket-api/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── dependencies.py
│   └── routers/
│       └── tickets.py
│
├── tests/
│   └── test_tickets.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Dipanshuk1/FastAPI-Python-Backend-Development.git
```

```bash
cd FastAPI-Python-Backend-Development/customer-support-api
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL Database

Create a PostgreSQL database using pgAdmin 4.

Add your database connection details to the `.env` file:

```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/your_database
```

Replace the database name, username, and password with your actual PostgreSQL credentials.

**Note:** Keep your `.env` file private and never push it to GitHub.

### 5. Run the Application

```bash
uvicorn app.main:app --reload
```

The application will run at:

http://127.0.0.1:8000

## 📖 API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

Use Swagger UI or Postman to test the endpoints.

## 🧪 Testing

Run automated tests using Pytest:

```bash
pytest
```

The project includes test cases for API functionality, including ticket creation, retrieval, updating, deletion, and error handling.

## 📊 Example Use Case

A customer raises a support ticket regarding a technical issue.

The API allows the support team to:

- Create the ticket
- Assign its priority
- Track its status
- Update ticket information
- Retrieve ticket statistics

## 🎯 Learning Objectives

Through this project, I practiced:

- Developing REST APIs using FastAPI
- Implementing CRUD operations
- Integrating FastAPI with PostgreSQL
- Working with SQLAlchemy ORM
- Validating data using Pydantic
- Handling HTTP status codes and exceptions
- Testing APIs using Postman and Pytest
- Structuring a backend project using modular routing

## 👨‍💻 Author

**Dipanshu Kumar**

B.Tech Graduate | Aspiring AI Engineer

GitHub: [Dipanshuk1](https://github.com/Dipanshuk1)

---

⭐ If you find this project useful, feel free to star the repository.
