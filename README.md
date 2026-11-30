# Job Application Tracker API

## Run it (Python 3.10 or newer)
    python -m venv venv
    venv\Scripts\activate          # Windows
    source venv/bin/activate       # Mac / Linux
    pip install -r requirements.txt
    uvicorn main:app --reload

Open http://127.0.0.1:8000/docs and use "Try it out".

## Endpoints
| Method | Path | Does |
|---|---|---|
| GET | / | Check the API is running |
| POST | /applications | Add an application |
| GET | /applications | List all |
| GET | /applications/{id} | Get one |

## Sample body for POST
    {"company": "Example Co", "role": "Backend Intern", "status": "applied"}

## Limits
Data is held in memory and is lost on restart. There is no login yet,
so run it only on your own computer for now.
