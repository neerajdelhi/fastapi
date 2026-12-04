# Tea API — FastAPI Project

A minimal FastAPI application for managing a tea collection. Provides CRUD endpoints for tea records with in-memory storage.

---

## Features

- **RESTful API** for tea management (create, read, update, delete)
- **Pydantic validation** for request/response models
- **In-memory storage** (list-based, resets on restart)
- **Auto-generated docs** via Swagger UI (`/docs`) and ReDoc (`/redoc`)

---

## Project Structure

```
fastapi/
├── main.py              # FastAPI application with tea endpoints
├── requirements.txt     # Python dependencies
├── .gitignore           # Git ignore rules
└── venv/                # Virtual environment (gitignored)
```

---

## Prerequisites

| Tool | Version | Install |
|------|---------|---------|
| **Python** | 3.10+ | [python.org](https://www.python.org/downloads/) |
| **pip** | latest | Included with Python |

---

## Quick Start

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd fastapi

# 2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the server
uvicorn main:app --reload
```

Server starts at: **http://127.0.0.1:8000**

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check / welcome message |
| `GET` | `/teas` | List all teas |
| `POST` | `/teas` | Create a new tea |
| `GET` | `/teas/{tea_id}` | Get a specific tea by index |
| `PUT` | `/teas/{tea_id}` | Update a tea by index |
| `DELETE` | `/teas/{tea_id}` | Delete a tea by index |

### Tea Model

```json
{
  "id": 1,
  "name": "Earl Grey",
  "origin": "China"
}
```

---

## Usage Examples

### Start the server

```bash
# Development (auto-reload)
uvicorn main:app --reload

# Production (no reload)
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Test with curl

```bash
# List teas (empty initially)
curl http://127.0.0.1:8000/teas

# Create a tea
curl -X POST http://127.0.0.1:8000/teas \
  -H "Content-Type: application/json" \
  -d '{"id": 1, "name": "Earl Grey", "origin": "China"}'

# Get all teas
curl http://127.0.0.1:8000/teas

# Get specific tea
curl http://127.0.0.1:8000/teas/0

# Update tea
curl -X PUT http://127.0.0.1:8000/teas/0 \
  -H "Content-Type: application/json" \
  -d '{"id": 1, "name": "Earl Grey", "origin": "India"}'

# Delete tea
curl -X DELETE http://127.0.0.1:8000/teas/0
```

### Interactive API Docs

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

---

## Development

### Run tests (if added)

```bash
pytest
```

### Format code

```bash
black main.py
isort main.py
```

### Lint

```bash
ruff check main.py
mypy main.py
```

---

## Deployment

### Docker (optional)

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t tea-api .
docker run -p 8000:8000 tea-api
```

### Environment Variables

No required environment variables for basic usage. For production, consider:

```bash
# Optional
UVICORN_WORKERS=4
UVICORN_HOST=0.0.0.0
UVICORN_PORT=8000
```

---

## Known Limitations

- **In-memory storage** — data is lost on server restart
- **Index-based access** — `/teas/{tea_id}` uses list index, not persistent ID
- **No authentication** — open access to all endpoints
- **No database** — for production, integrate SQLAlchemy + PostgreSQL/SQLite

---

## Extending the Project

Ideas for enhancements:

1. **Add persistent storage** — SQLite with SQLAlchemy or async databases
2. **Add authentication** — JWT tokens, OAuth2
3. **Add pagination** — `skip`/`limit` query params for `/teas`
4. **Add search/filter** — query by name, origin
5. **Add validation** — unique IDs, required fields
6. **Add tests** — pytest with `httpx.AsyncClient`
7. **Add logging** — structured logging with `structlog`
8. **Add metrics** — Prometheus endpoint

---

## License

MIT — free to use, modify, distribute.