# Expense Tracker (Python + MySQL)
A simple command-line application to track expenses using Python and MySQL.

## Features
- Add new expenses
- List all expenses
- Calculate total spending
- Delete expenses
- Uses MySQL for persistent storage

## Technologies
- Python
- MySQL
- SQL CRUD operations

## How to Run
1. Create and activate a virtual environment:

    python -m venv venv
    venv\Scripts\activate  

2. Install dependencies:

    pip install -r requirements.txt

3. Create the database and table in MySQL:

    CREATE DATABASE expense_tracker;

    USE expense_tracker;

    CREATE TABLE expenses (
        id INT AUTO_INCREMENT PRIMARY KEY,
        category VARCHAR(50),
        amount DECIMAL(10,2),
        description VARCHAR(255),
        date DATE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

4. Update db.py with your MySQL credentials.

5. Run the app:
    
    python app.py