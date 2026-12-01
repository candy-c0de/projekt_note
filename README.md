# projekt_note

This project builds upon my `note_sql` repo, adding full multi-user authentication (JWT), secure password hashing, SQLModel integration (SQLite), and user-specific note ownership.

## Installation

Note: All commands are intended for Linux. \n
Note: All four files (`main.py`, `models.py`, `database.py` and `auth.py`) need to be in the same directory.

Python 3 must be installed:
```bash
sudo apt update && sudo apt install python3
```

Create and activate a virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

The following libraries must be installed:
```bash
pip install fastapi sqlmodel uvicorn pyjwt "pwdlib[argon2]" python-multipart
```

Start Uvicorn (in the same directory where `main.py` is located):
```bash
uvicorn main:app --reload
```


## Usage

Base URL: `http://127.0.0.1:8000`

### Authentication

`POST /register` (Register a new user; JSON body: `username` and `password`)

`POST /login` (Authenticate with `username` and `password` form data to receive a JWT access token)

*(In `/docs`, click the **Authorize** button at the top right to log in and test the protected endpoints below.)*

### Notes (Protected – Requires Login)

`POST /` (Create a new note for the logged-in user; JSON body: `title` and `note`)

`GET /` (Retrieve all notes belonging to the logged-in user)

`PUT /{id_url}` (Update an existing note by ID; JSON body: `title` and `note`)

`DELETE /{id_url}` (Delete an existing note by ID)

*(All endpoints can be tested under `/docs`)*

