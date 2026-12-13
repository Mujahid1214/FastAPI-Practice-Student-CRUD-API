# FastAPI Practice: Student CRUD API

A beginner-friendly FastAPI project that implements a full CRUD API (Create, Read, Update, Delete) for managing students, using an in-memory dictionary as the data store.

Built while learning FastAPI from scratch as part of my AI Engineer roadmap.

## Features

- Path parameters with validation (`Path(gt=0, lt=6)`)
- Query parameters (search student by name)
- Request body validation with Pydantic models
- Optional fields for partial updates
- Full CRUD: `GET`, `POST`, `PUT`, `DELETE`
- Auto-generated interactive docs (Swagger UI and ReDoc)

## Tech Stack

- Python 3.11
- FastAPI
- Pydantic
- Uvicorn

## Project Structure

```
LangChain_Code/
├── FastApi_Practice.py   # API code
├── templates/            # (optional) Jinja2 HTML templates
└── README.md
```

## Installation

```bash
git clone https://github.com/Mujahid1214/FastAPI-Practice-Student-CRUD-API.git
cd <your-repo-name>

python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

pip install fastapi uvicorn
```

## Run the Server

```bash
uvicorn FastApi_Practice:app --reload
```

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home route |
| GET | `/get-student/{student_id}` | Get a student by ID (ID must be between 1 and 5) |
| GET | `/get-by-name?name=Ali` | Search a student by name |
| POST | `/create_student/{student_id}` | Create a new student |
| PUT | `/update-student/{student_id}` | Update student details (partial update) |
| DELETE | `/delete-student/{student_id}` | Delete a student |

## Data Models

```python
class Student(BaseModel):
    name: str
    phone: int
    address: str

class Update_Student(BaseModel):
    name: Optional[str] = None
    phone: Optional[int] = None
    address: Optional[str] = None
```

## Example Requests

**Create a student**

```http
POST /create_student/3
Content-Type: application/json

{
  "name": "Zain",
  "phone": 3001234567,
  "address": "Islamabad"
}
```

**Search by name**

```http
GET /get-by-name?name=Ali
```

**Update a student**

```http
PUT /update-student/1
Content-Type: application/json

{
  "address": "Peshawar"
}
```

**Delete a student**

```http
DELETE /delete-student/2
```

## What I Learned

- Path vs query parameters
- Validating input with `Path()` constraints
- Pydantic models for request bodies
- `Optional` fields for partial updates
- Handling errors and missing resources
- Reading errors such as `NameError` and Pydantic's non-annotated field error

## Next Steps

- Replace the in-memory dict with a database (SQLite / PostgreSQL)
- Use proper `HTTPException` status codes (404, 409)
- Add response models and authentication
- Deploy with Docker

## About Me

**Mujahid Hussain**, Full Stack AI Engineer

7+ years of experience in automation, web scraping, RAG systems, and AI agents (n8n, LangChain, LangGraph, FastAPI). Top Rated on Upwork with a 100% Job Success Score and 100+ completed projects. BS Computer Science, NUML Islamabad.

- GitHub: [Mujahid1214](https://github.com/Mujahid1214)
- LinkedIn: [mujahid-hussain](https://www.linkedin.com/in/mujahid-hussain-b20518226)
- Email: mujahid2244@gmail.com

## License

MIT
