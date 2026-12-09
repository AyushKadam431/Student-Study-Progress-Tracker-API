# Student Study Progress Tracker API

A modular, RESTful backend API built with **FastAPI**, **PostgreSQL**, and **SQLAlchemy** that helps students organize subjects, topics, and subtopics with automatic bottom-up deadline and completion status propagation.

## Key Features
- **JWT Authentication & Security:** Secure student registration and OAuth2 password-flow login with bcrypt password hashing.
- **Hierarchical Study Organization:** Structured 3-level hierarchy (`Subjects` → `Topics` → `SubTopics`) with PostgreSQL `ON DELETE CASCADE` integrity.
- **Automatic Bottom-Up Rollup Engine:** Adding, updating, or deleting a `SubTopic` or `Topic` automatically recalculates parent deadlines (in days) and flips parent statuses (`pending` / `completed`).
- **Granular Progress Analytics:** Dedicated `/student/progress` endpoint calculating overall topic-level completion percentage, remaining study days, and per-subject breakdowns.
- **Standardized API Responses:** Consistent JSON response envelope (`status`, `message`, `data`) across endpoints with global HTTP exception handling.

## Tech Stack
- **Framework:** FastAPI (Python 3.10)
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Validation:** Pydantic v2
- **Authentication:** OAuth2 with JWT (`python-jose`, `passlib`)

## Project Architecture
```text
app/
├── core/           # Database connection & JWT security utilities
├── models/         # SQLAlchemy ORM models
├── schemas/        # Pydantic request/response DTOs
├── repositories/   # Database query & persistence layer
├── services/       # Business logic & hierarchical rollup rules
├── routers/        # FastAPI route controllers
└── main.py         # Application entry point & global exception handlers
```

## Setup & Local Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/AyushKadam431/Student-Study-Progress-Tracker-API.git
   cd StudentStudyProgressTrackerAPI/app
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Copy `.env.example` to `.env` and fill in your PostgreSQL credentials and JWT secret key:
   ```env
   DATABASE_URL=postgresql://username:password@localhost:5432/study_tracker_db
   SECRET_KEY=your_secret_key_here
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

5. **Set up PostgreSQL database**
   - Create a PostgreSQL database matching the name in your `DATABASE_URL` (e.g., `study_tracker_db`).
   - Open the **Query Tool** in pgAdmin (or `psql`) and run the following SQL script to create all required tables with `ON DELETE CASCADE` constraints:

   ```sql
   CREATE TABLE students (
       student_id SERIAL PRIMARY KEY,
       student_name VARCHAR(30) NOT NULL,
       username VARCHAR(30) UNIQUE NOT NULL,
       password VARCHAR(255) NOT NULL
   );

   CREATE TABLE subjects (
       subject_id SERIAL PRIMARY KEY,
       subject_name VARCHAR(30) NOT NULL,
       deadline VARCHAR(10) NOT NULL,
       status VARCHAR(10),
       student_id INTEGER NOT NULL REFERENCES students(student_id) ON DELETE CASCADE
   );

   CREATE TABLE topics (
       topic_id SERIAL PRIMARY KEY,
       topic_name VARCHAR(30) NOT NULL,
       deadline VARCHAR(10) NOT NULL,
       status VARCHAR(10),
       subject_id INTEGER NOT NULL REFERENCES subjects(subject_id) ON DELETE CASCADE
   );

   CREATE TABLE subtopics (
       subtopic_id SERIAL PRIMARY KEY,
       subtopic_name VARCHAR(30) NOT NULL,
       deadline VARCHAR(10) NOT NULL,
       status VARCHAR(10),
       topic_id INTEGER NOT NULL REFERENCES topics(topic_id) ON DELETE CASCADE
   );
   ```

6. **Run the development server**
   ```bash
   uvicorn app.main:app --reload
   ```
   Open **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)** in your browser to explore and test all endpoints via Swagger UI.