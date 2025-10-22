# ☕ Cafe Management System (Python + MySQL)

A simple console-based cafe management system built with Python and MySQL.  
This is my first project working with SQL and database connections in Python.

## 🚀 Features
- Add and view customers and employees  
- Create and manage orders  
- Assign orders to employees  
- Update order statuses  
- Manage menu items  

## 🧩 Tech Stack
- Python 3
- MySQL
- mysql-connector-python
- python-dotenv

## ⚙️ Setup

1. Clone this repo  
   ```bash
   git clone https://github.com/yourusername/cafe-management.git
   cd cafe-management
Create and configure your .env file:

env
Copy code
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=cafe
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Import the database schema:

bash
Copy code
mysql -u root -p < cafe.sql
Run the app:

bash
Copy code
python console_app.py
📂 Project structure
bash
Copy code
.
├── cafe.sql             # Database schema
├── console_app.py       # CLI interface
├── server.py            # Business logic and SQL operations
├── database.py          # DB connection using dotenv
├── requirements.txt     # Dependencies
├── .env.example         # Example environment config
└── README.md            # Project description
