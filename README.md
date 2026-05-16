# Employee Management System

A simple Python REST API using Flask to manage employee data.

## Setup

```bash
pip install flask
python app.py
```

## API Endpoints

| Method | Endpoint            | Description          |
|--------|---------------------|----------------------|
| GET    | /employees          | Get all employees    |
| GET    | /employees/<id>     | Get one employee     |
| POST   | /employees          | Add new employee     |
| PUT    | /employees/<id>     | Update employee      |
| DELETE | /employees/<id>     | Delete employee      |

## Tech Stack
- Python 3
- Flask
- JSON (mock database)