## Smart Task Manager
A full-stack task management application built with Flask and PostgreSQL. This system features real-time updates using Socket.IO, secure user authentication, and a dynamic dashboard for tracking task completion analytics.

## Features
User Authentication: Secure registration and login system.

Task Management: Create and track tasks with different priority levels (Low, Medium, High).

Real-time Updates: Instant UI synchronization across multiple clients using WebSockets.

Analytics Dashboard: Automatic calculation of total tasks, completed tasks, and pending tasks.

Relational Database: Persistent data storage using PostgreSQL with SQLAlchemy ORM.

Tech Stack
Backend: Python, Flask, Flask-SQLAlchemy, Flask-SocketIO.

Frontend: HTML5, CSS3, JavaScript (ES6+), Bootstrap 5.

Database: PostgreSQL 17.

Environment: Python Virtual Environment (venv), Dotenv for configuration.

Project Structure
![alt text](image.png)

Installation and Setup
1. Prerequisites
Python 3.10 or higher.

PostgreSQL 17 installed and running.

2. Clone the Repository
Bash
cd F:\smart_task_manager
3. Set Up Virtual Environment
Bash
python -m venv venv
.\venv\Scripts\activate
pip install flask flask-sqlalchemy flask-socketio psycopg2-binary python-dotenv flask-login
4. Database Configuration
Create a database named task_manager_db in PostgreSQL. Create a .env file in the root directory:

Plaintext
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@127.0.0.1:5432/task_manager_db
SECRET_KEY=your_secret_key_here
5. Initialize Database
Run the application to trigger table creation:

Bash
python app.py
API Endpoints
GET /api/tasks: Fetches all tasks and statistics for the logged-in user.

POST /api/tasks: Creates a new task.

PUT /api/tasks/: Updates task status to "Completed".

Usage
Register a new account at /register.

Login with your credentials.

Add tasks via the dashboard.

Mark tasks as complete to update real-time analytics.

## CHEAT SHEET :

1. Database Management (PostgreSQL & SQL)These commands were used to handle authentication and database structure inside pgAdmin 4 or the terminal.CommandPurposeALTER USER postgres WITH PASSWORD 'RAJINDER';Sets the database password to match your code.GRANT ALL PRIVILEGES ON DATABASE task_manager_db TO postgres;Ensures your user has full access to the project database.SELECT * FROM users;Displays all registered users in the database.DROP TABLE tasks;Deletes the tasks table (used if you need to reset the schema).

## Working of this project 

![alt text](image-1.png)

Login : ![alt text](image-2.png)

register :![alt text](image-3.png)

Home page : ![alt text](image-4.png)

Result : ![alt text](image-5.png)

