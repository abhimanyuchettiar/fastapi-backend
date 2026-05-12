# FastAPI Backend

A production-grade REST API built with FastAPI, PostgreSQL, SQLAlchemy, JWT authentication, Docker, and pytest.

## Tech Stack

- **FastAPI** — web framework for building APIs
- **PostgreSQL** — relational database
- **SQLAlchemy** — ORM for Python ↔ SQL translation
- **Pydantic** — data validation and serialisation
- **bcrypt** — password hashing
- **JWT (python-jose)** — stateless authentication
- **Docker & docker-compose** — containerisation
- **pytest** — automated testing

## Features

- Full CRUD for posts (Create, Read, Update, Delete)
- User registration with hashed passwords
- JWT-based login and protected routes
- Clean project structure with APIRouter
- Dockerised with a separate PostgreSQL container
- Automated test suite with pytest

## Project Structure

```
├── main.py              # App entry point, router registration
├── database.py          # SQLAlchemy engine, session, get_db()
├── models.py            # ORM table definitions (Post, User)
├── utils.py             # Password hashing helpers
├── oauth2.py            # JWT utilities and route protection
├── routers/
│   ├── posts.py         # /posts endpoints
│   ├── users.py         # /users endpoints
│   └── auth.py          # /login endpoint
├── tests/
│   └── test_posts.py    # pytest test suite
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Getting Started

### Running Locally

1. Clone the repo:
```bash
git clone https://github.com/abhimanyuchettiar/fastapi-backend.git
cd fastapi-backend
```

2. Create a virtual environment and install dependencies:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. Create a `.env` file in the root directory:
```
DATABASE_HOSTNAME=localhost
DATABASE_PORT=5432
DATABASE_NAME=fastapi_db
DATABASE_USERNAME=your_postgres_username
DATABASE_PASSWORD=your_postgres_password
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

4. Start the server:
```bash
uvicorn main:app --reload
```

5. Visit `http://127.0.0.1:8000/docs` for the interactive API documentation.

### Running with Docker

1. Make sure Docker Desktop is running.

2. Start all services:
```bash
docker compose up --build
```

This starts both the API and a PostgreSQL container. The API will be available at `http://localhost:8000`.

## API Endpoints

### Posts
| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | /posts/ | Get all posts | No |
| POST | /posts/ | Create a post | Yes |
| GET | /posts/{id} | Get a single post | No |
| PUT | /posts/{id} | Update a post | Yes |
| DELETE | /posts/{id} | Delete a post | Yes |

### Users
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /users/ | Register a new user |

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /login | Login and receive a JWT token |

## Running Tests

```bash
pytest tests/ -v
```

## Authentication Flow

1. Register a user via `POST /users/`
2. Login via `POST /login` to receive a JWT token
3. Include the token as a Bearer token in the Authorization header for protected routes
4. Token expires after 30 minutes
