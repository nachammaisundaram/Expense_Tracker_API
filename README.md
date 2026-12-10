# Expense Tracker API

A RESTful Expense Tracker API developed using Python, FastAPI, SQLAlchemy, and SQLite.

## Features

- Create new expenses
- Retrieve all expenses
- Retrieve an expense by ID
- Update existing expenses
- Delete expenses
- Calculate total expenses

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Swagger UI

## Project Structure

D4_ExpenseTracker_API/
│
├── main.py
├── database.py
├── requirements.txt
├── .gitignore
└── README.md

## Installation

1. Clone the repository:

   git clone <your-repository-url>

2. Navigate to the project directory:

   cd D4_ExpenseTracker_API

3. Install dependencies:

   pip install -r requirements.txt

4. Start the FastAPI server:

   uvicorn main:app --reload

## API Documentation

Open Swagger UI in your browser:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /expensetracker | Create an expense |
| GET | /expensetracker | Get all expenses |
| GET | /expensetracker/{expense_id} | Get expense by ID |
| PUT | /expensetracker/{expense_id} | Update an expense |
| DELETE | /expensetracker/{expense_id} | Delete an expense |
| GET | /expensetracker/total | Calculate total expenses |

## Database

SQLite is used for persistent data storage, and SQLAlchemy handles database operations through Python.

## Learning Outcome

Practiced building REST APIs, implementing CRUD operations, database integration, dependency injection, and aggregate SQL queries using FastAPI and SQLAlchemy.
