# Job Application Tracker API

A lightweight REST API for tracking job applications, built with **Python** and **FastAPI**. Log where you've applied, what role it was for, and where each application stands, all through clean, documented endpoints.

## Tech Stack
- Python 3.10+
- FastAPI
- Uvicorn (ASGI server)
- Pydantic (request validation)

## Features
- Add a new job application
- List all applications
- Fetch a single application by ID
- Automatic input validation
- Clear 404 error when an application doesn't exist
- Interactive API docs (Swagger UI) out of the box

## Quick Start

### 1. Clone the project and enter the folder
```bash
cd job-application-tracker
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
```

```bash
# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the server
```bash
uvicorn main:app --reload
```

The API is now live at `http://127.0.0.1:8000`.

### 5. Explore the docs
Open **http://127.0.0.1:8000/docs**, pick an endpoint and click **Try it out**.

## API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check |
| `POST` | `/applications` | Create an application |
| `GET` | `/applications` | List all applications |
| `GET` | `/applications/{id}` | Get one application by ID |

### Create an application

**Request** - `POST /applications`
```json
{
  "company": "Example Co",
  "role": "Backend Intern",
  "status": "applied"
}
```

**cURL**
```bash
curl -X POST http://127.0.0.1:8000/applications \
  -H "Content-Type: application/json" \
  -d '{"company": "Example Co", "role": "Backend Intern", "status": "applied"}'
```

### Get one application
```bash
curl http://127.0.0.1:8000/applications/1
```

If the ID doesn't exist, the API responds with a `404 Not Found` error.

## Project Structure
```
job-application-tracker/
├── main.py            # FastAPI app and endpoints
├── requirements.txt   # Python dependencies
└── README.md
```

## Known Limitations
- **In-memory storage:** data is lost whenever the server restarts.
- **No authentication:** run it locally only, not on a public network.

## Roadmap
- [ ] Persist data with SQLite
- [ ] Edit and delete endpoints
- [ ] User login and authentication
- [ ] Deploy online

## License
Add a license of your choice (for example, MIT) before sharing this project publicly.
