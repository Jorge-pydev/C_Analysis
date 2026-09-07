# Company Analysis — Business Analysis Platform (FastAPI + PostgreSQL + Docker)

Company Analysis is a complete business analysis platform featuring **data pipelines**, validation, cleaning, REST APIs built with **FastAPI**, **JWT authentication**, role-based permissions, an **admin panel**, interactive visualizations with **Chart.js**, and a **PostgreSQL** database.

The project includes a modular backend, integrated frontend, automated tests with **Pytest**, and full deployment using **Docker Compose**.

---

## Main Features

### Backend (FastAPI)
- Modular architecture (`core`, `routers`, `services`, `models`, `schemas`).
- Fully documented REST APIs (Swagger / OpenAPI).
- CRUD operations for **watchlists** and other resources.
- **JWT authentication** with access & refresh tokens.
- **Role-based permission system**.
- Admin panel using Jinja2 templates.
- Custom middlewares.
- Strict validation with **Pydantic v2**.

### Data Pipelines
- Data cleaning, validation, and transformation.
- Built with **Pandas**, **Numpy**, and **PyArrow**.
- Integration with external APIs using `httpx`.
- Efficient ETL processes.

### Frontend (Integrated)
Located inside `app/static` and `app/templates`:
- Dynamic dashboards.
- Interactive charts using **Chart.js**.
- Admin pages and user interface.
- Authentication integrated with backend.

### Database
- **PostgreSQL** (containerized).
- ORM with **SQLAlchemy 2.0**.
- Automatic initialization via Docker (no migrations required).

### Security
- Password hashing with **bcrypt**.
- JWT tokens via `python-jose`.
- Email validation with `email-validator`.

### Testing
- Unit and integration tests with **Pytest**.
- Reusable fixtures.
- FastAPI test client.

### DevOps / Infrastructure
- **Docker Compose** for full environment orchestration.
- Environment variables managed with **Pydantic Settings**.
- ASGI server with **Uvicorn**.

---

## Project Structure

Based on the folder listing provided in the project:

> The document shows the main structure under `app/`, including folders such as `core`,
> `database`, `middleware`, `models`, `routers`, `schemas`, `services`,
> `static`, `templates`, and `utils`. 

```text
C_Analysis/
│
├── app/
│   ├── core/
│   ├── database/
│   ├── middleware/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   ├── static/
│   │   ├── css/
│   │   ├── img/
│   │   └── js/
│   └── templates/
│       └── admin/
│
├── data/
├── scripts/
├── docker-compose.yml
├── requirements.txt
└── README.md
```
## Technologies Used
### Backend
>Python
> 
>FastAPI
> 
>SQLAlchemy 2.0
> 
>Pydantic v2
> 
>Uvicorn

### Data
>Pandas
> 
>Numpy
> 
>PyArrow

### Security
>JWT (python-jose)
> 
>bcrypt

### Frontend
>Chart.js
> 
>HTML / CSS / JS
>
>Jinja2 templates

### Database
>PostgreSQL
> 
>psycopg2-binary

### Infrastructure
>Docker
> 
>Docker Compose

### Testing
>Pytest

## Installation & Setup
1. Clone the repository
>bash:
> 
>git clone https://github.com/Jorge_pydev/C_Analysis.git
> 
>cd C_Analysis
2. Create environment variables
>Create the .env with your PosgreSQL info:
> 
>DATABASE_URL=postgresql://user:password@db:5432/c_analysis
> 
>SECRET_KEY=secretkey
3. Run with Docker Compose
>bash:
> 
>docker compose up --build
4. Access the application
>API docs: http://localhost:8000/docs
>
>Frontend dashboard: http://localhost:8000
>
>Admin panel:  (admin@example.com / admin1234)

## Running Tests (still not completely implemented)
>bash:
> 
>pytest -v
