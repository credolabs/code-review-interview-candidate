# Todo App

A small todo list with a Django JSON API and a plain-JavaScript frontend.

## What it does

- Users authenticate with a token (`Authorization: Token <key>`).
- Each user can create, complete, reorder, and delete todos.
- **Each user sees and manages only their own todos.**
- The frontend is a single page that lists todos and supports add / toggle / delete.

## Requirements

- Python 3.13
- Django 5.2 (see `requirements.txt`)

## Setup

```bash
python3.13 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed         # creates demo users alice + bob with tokens
python manage.py runserver
```

Open http://localhost:8000/. The frontend is configured with the demo `alice` token.

## API

| Method | Path                   | Description                     |
|--------|------------------------|---------------------------------|
| GET    | `/api/todos/`          | List the current user's todos   |
| POST   | `/api/todos/`          | Create a todo `{ "title": … }`  |
| PATCH  | `/api/todos/<id>/`     | Update `title` / `completed`    |
| DELETE | `/api/todos/<id>/`     | Delete a todo                   |
| POST   | `/api/todos/reorder/`  | Reorder `{ "order": [id, …] }`  |

## Tests

```bash
python manage.py test
```
