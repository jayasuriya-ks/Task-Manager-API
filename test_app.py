from app import app
from unittest.mock import MagicMock, patch
import os



def test_home():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json() == {
        "message": "Task Manager API is running!"
    }

def test_create_task_without_title():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.post(
        "/tasks",
        json = {"description": "Task wihout title"}
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Title is required"
    }

def test_create_task_with_title():

    client = app.test_client()

    response = client.post(
        "/tasks",
        json={"title": ""}
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Title is required"

def test_create_task_with_whitespace_title():

    client = app.test_client()

    response = client.post(
        "/tasks",
        json={"title": " "}
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Title is required"

def test_create_task_with_long_title():

    client = app.test_client()

    response = client.post(
        "/tasks",
        json={"title": "A" * 151}
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == ("Title must be 150 characters or fewer")


def test_create_task_with_non_object_json():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.post(
        "/tasks",
        json=["Task 1", "Task 2"]
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Request body must be a JSON object"
    }


def test_create_task_with_invalid_description():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.post(
        "/tasks",
        json={
            "title": "Test Task",
            "description": 123
        }
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Description must be a string"
    }


def test_create_task_with_non_string_title():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.post(
        "/tasks",
        json={"title": 123}
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Title is required"
    }


@patch("app.get_db_connection")
def test_create_task_with_150_character_title(mock_db):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.lastrowid = 1

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.post(
        "/tasks",
        json={"title": "A" * 150}
    )

    assert response.status_code == 201
    assert len(response.get_json()["task"]["title"]) == 150

    mock_connection.commit.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


def test_update_task_with_invalid_completed_value():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.put(
        "/tasks/1",
        json={
            "title": "Updated Task",
            "description": "Testing invalid completed value",
            "completed": "yes"
        }
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Completed must be true or false"
    }


def test_update_task_without_title():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.put(
        "/tasks/1",
        json={"description": "Updated description"}
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Title is required"
    }


def test_update_task_with_empty_title():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.put(
        "/tasks/1",
        json={
            "title": "",
            "description": "Updated description",
            "completed": False
        }
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Title is required"
    }


def test_update_task_with_long_title():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.put(
        "/tasks/1",
        json={
            "title": "A" * 151,
            "description": "Testing long title",
            "completed": False
        }
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Title must be 150 characters or fewer"
    }


def test_update_task_with_invalid_description():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.put(
        "/tasks/1",
        json={
            "title": "Updated Task",
            "description": 123,
            "completed": False
        }
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Description must be text"
    }

@patch("app.get_db_connection")
def test_create_task_successfully(mock_db):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.lastrowid = 101

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.post(
        "/tasks",
        json={
            "title": "Build Task Manager API",
            "description": "Testing successful task creation"
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["message"] == "Task created successfully"
    assert data["task"]["id"] == 101
    assert data["task"]["title"] == "Build Task Manager API"
    assert data["task"]["description"] == "Testing successful task creation"
    assert data["task"]["completed"] is False

    mock_cursor.execute.assert_called_once()
    mock_connection.commit.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_get_tasks_successfully(mock_db):
    from datetime import datetime

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor

    mock_cursor.fetchall.return_value = [
        {
            "id": 2,
            "title": "Learn Flask",
            "description": "Practice REST APIs",
            "completed": 0,
            "created_at": datetime(2026, 12, 5, 10, 30, 0)
        }
    ]

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/tasks")

    assert response.status_code == 200

    data = response.get_json()

    assert len(data["tasks"]) == 1
    assert data["tasks"][0]["id"] == 2
    assert data["tasks"][0]["title"] == "Learn Flask"
    assert data["tasks"][0]["created_at"] == "2026-12-05T10:30:00"

    mock_cursor.execute.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_get_tasks_when_empty(mock_db):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.fetchall.return_value = []

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.get_json() == {"tasks": []}

    mock_cursor.execute.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_get_tasks_with_null_created_at(mock_db):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor

    mock_cursor.fetchall.return_value = [
        {
            "id": 3,
            "title": "Test task",
            "description": "Testing null timestamp",
            "completed": 0,
            "created_at": None
        }
    ]

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/tasks")

    assert response.status_code == 200

    data = response.get_json()
    assert data["tasks"][0]["created_at"] is None
    assert data["tasks"][0]["title"] == "Test task"

    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()



@patch("app.get_db_connection")
def test_get_tasks_database_error(mock_db):
    from mysql.connector import Error

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.execute.side_effect = Error("Database error")

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/tasks")

    assert response.status_code == 500
    assert response.get_json() == {
        "error": "Database operation failed"
    }

    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()



@patch("app.get_db_connection")
def test_update_task_successfully(mock_db):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.rowcount = 1

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.put(
        "/tasks/1",
        json={
            "title": "Updated Task",
            "description": "Updated description",
            "completed": True
        }
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["message"] == "Task updated successfully"
    assert data["id"] == 1
    assert data["title"] == "Updated Task"
    assert data["description"] == "Updated description"
    assert data["completed"] is True

    mock_cursor.execute.assert_called_once()
    mock_connection.commit.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_update_nonexistent_task(mock_db):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor

    mock_cursor.rowcount = 0
    mock_cursor.fetchone.return_value = None

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.put(
        "/tasks/999",
        json={
            "title": "Updated Task",
            "description": "Testing missing task",
            "completed": False
        }
    )

    assert response.status_code == 404
    assert response.get_json() == {"error": "Task not found"}

    assert mock_cursor.execute.call_count == 2
    mock_connection.commit.assert_not_called()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_update_task_without_changes(mock_db):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor

    mock_cursor.rowcount = 0
    mock_cursor.fetchone.return_value = {"id": 1}

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.put(
        "/tasks/1",
        json={
            "title": "Existing Task",
            "description": "Existing description",
            "completed": False
        }
    )

    assert response.status_code == 200
    assert response.get_json()["message"] == "Task updated successfully"

    assert mock_cursor.execute.call_count == 2
    mock_connection.commit.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_update_task_database_error(mock_db):
    from mysql.connector import Error

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.execute.side_effect = Error("Database error")

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.put(
        "/tasks/1",
        json={
            "title": "Updated Task",
            "description": "Testing database error",
            "completed": True
        }
    )

    assert response.status_code == 500
    assert response.get_json() == {
        "error": "Database operation failed"
    }

    mock_connection.rollback.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_delete_task_successfully(mock_db):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.rowcount = 1

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.delete("/tasks/1")

    assert response.status_code == 200

    data = response.get_json()

    assert data["message"] == "Task deleted successfully"
    assert data["id"] == 1

    mock_cursor.execute.assert_called_once()
    mock_connection.commit.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_delete_nonexistent_task(mock_db):
    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.rowcount = 0

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.delete("/tasks/999")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Task not found"}

    mock_cursor.execute.assert_called_once()
    mock_connection.commit.assert_not_called()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_delete_task_database_error(mock_db):
    from mysql.connector import Error

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.execute.side_effect = Error("Database error")

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.delete("/tasks/1")

    assert response.status_code == 500
    assert response.get_json() == {
        "error": "Database operation failed"
    }

    mock_connection.rollback.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_create_task_database_error(mock_db):
    from mysql.connector import Error

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor
    mock_cursor.execute.side_effect = Error("Database error")

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.post(
        "/tasks",
        json={
            "title": "Test Task",
            "description": "Testing database failure"
        }
    )

    assert response.status_code == 500
    assert response.get_json() == {
        "error": "Database operation failed"
    }

    mock_connection.commit.assert_not_called()
    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_db_check_successfully(mock_db):
    mock_connection = MagicMock()

    mock_db.return_value = mock_connection
    mock_connection.is_connected.return_value = True

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/db-check")

    assert response.status_code == 200
    assert response.get_json() == {
        "message": "MySQL connection successful!"
    }

    mock_connection.close.assert_called_once()


@patch("app.get_db_connection")
def test_db_check_connection_failure(mock_db):
    from mysql.connector import Error

    mock_db.side_effect = Error("Connection failed")

    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/db-check")

    assert response.status_code == 500
    assert response.get_json() == {
        "error": "Could not connect to the database"
    }


def test_home_page():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/ui")

    assert response.status_code == 200
    assert b"Task Manager" in response.data


def test_update_task_with_non_object_json():
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.put(
        "/tasks/1",
        json=["Task 1", "Task 2"]
    )

    assert response.status_code == 400
    assert response.get_json() == {
        "error": "Request body must be JSON"
    }


@patch("app.mysql.connector.connect")
def test_get_db_connection(mock_connect):
    from app import get_db_connection

    get_db_connection()

    mock_connect.assert_called_once_with(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


