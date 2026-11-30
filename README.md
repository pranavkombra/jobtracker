# Job Application Tracker API

A small REST API built with **Python and FastAPI** to keep track of job applications.

## Features
- Add a job application
- List all applications
- View one application by ID
- Input validation and a "not found" error

## Getting Started
Requires Python 3.10 or newer.

**1. Create a virtual environment**

```bash
python -m venv venv
```

**2. Activate it**

```bash
# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

**3. Install dependencies and start the server**

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

**4. Try it**

Open http://127.0.0.1:8000/docs, choose an endpoint and click **Try it out**.

## API Endpoints
| Method | Path | Description |
|---|---|---|
| GET | `/` | Check that the API is running |
| POST | `/applications` | Add an application |
| GET | `/applications` | List all applications |
| GET | `/applications/{id}` | Get one application |

## Sample Request
Body for `POST /applications`:

```json
{
  "company": "Example Co",
  "role": "Backend Intern",
  "status": "applied"
}
```

## Current Limitations
- Data is stored in memory and is lost when the server restarts
- There is no login yet, so run it only on your own computer

## Planned Improvements
- Add a SQLite database
- Add edit and delete endpoints
- Add user login
- Deploy online
