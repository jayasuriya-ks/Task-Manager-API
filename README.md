# Task Manager REST API

## Overview

A task management application built using Python, Flask, MySQL, HTML, CSS, and JavaScript. It provides REST API endpoints and a lightweight web interface to create, retrieve, update, complete, and delete tasks.

## Features

- Create tasks with a title and optional description
- Retrieve and display saved tasks
- Edit task titles and descriptions
- Mark tasks as completed or pending
- Delete tasks
- Validate input and handle API errors
- Store task information in a MySQL database
- Provide a lightweight web interface
- Automated API testing using Pytest

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Database | MySQL |
| Frontend | HTML, CSS, JavaScript |
| API Testing | Postman |
| Automated Testing | Pytest, pytest-cov |
| Version Control | Git, GitHub |

## Project Structure

```text
Task-Manager-API/
│
├── templates/
│ └── index.html
│
├── app.py
├── test_app.py
├── requirements.txt
├── schema.sql
├── DATABASE_SCHEMA.md
├── .gitignore
└── README.md
```

## Database Schema

**Database:** `task_manager_db`

**Table:** `tasks`

| Column | Type | Description |
|---|---|---|
| id | INT | Auto-increment primary key |
| title | VARCHAR(150) | Required task title |
| description | TEXT | Optional task description |
| completed | TINYINT(1) | Task status: 0 = Pending, 1 = Completed |
| created_at | TIMESTAMP | Task creation timestamp |

The database setup is available in `schema.sql`. Refer to `DATABASE_SCHEMA.md` for additional schema documentation.

## API Endpoints

**Base URL:** `http://127.0.0.1:5000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check whether the API is running |
| GET | `/db-check` | Check database connectivity |
| GET | `/tasks` | Retrieve tasks |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/<task_id>` | Update task details or status |
| DELETE | `/tasks/<task_id>` | Delete a task |
| GET | `/ui` | Open the web interface |

### Example: Create a Task

**Request:** `POST /tasks`

**Content-Type:** `application/json`

**Request Body:**

```json
{
  "title": "Learn Flask",
  "description": "Practice REST API development"
}
```

## Setup and Installation

### 1. Prerequisites

- Python
- MySQL Server
- Git

### 2. Clone the Repository

```bash
git clone https://github.com/jayasuriya-ks/Task-Manager-API.git
cd Task-Manager-API
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

**Activate the virtual environment on Windows:**

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory and configure your MySQL connection details:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=task_manager_db
```

Replace the example credentials with your own MySQL configuration.

**Note:** Do not upload `.env` files or database credentials to GitHub.

### 6. Create the Database

Execute `schema.sql` using your MySQL client to create the database and required table.

### 7. Run the Application

```bash
python app.py
```

Open the web interface:

```text
http://127.0.0.1:5000/ui
```

## Testing and Results

### Run Automated Tests

Execute the test suite:

```bash
pytest
```

### Generate Test Coverage Report

```bash
pytest --cov=app --cov-report=term-missing
```

### Verified Results

| Metric | Result |
|---|---:|
| Automated Tests Passed | 32 |
| Test Coverage | 99% |
| Test Framework | Pytest |

API endpoints can also be tested manually using Postman.

## Future Improvements

- Implement user authentication and authorization
- Add task filtering and sorting
- Improve task status indicators
- Deploy the application online

## Author

Developed as a backend development portfolio project to demonstrate REST API development, MySQL database integration, input validation, error handling, and automated testing.
