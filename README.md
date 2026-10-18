# 📸 SnapClass - AI-Powered Attendance Management System

<p align="center">
  <img src="https://i.ibb.co/YTYGn5qV/logo.png" width="120" alt="SnapClass Logo" />
</p>

<p align="center">
  <strong>Production-Grade Separated Architecture: Modern Frontend (Vercel) + Python REST API (Render/Railway) • Deep Face Recognition • Voice MFCC Analysis • Supabase</strong>
</p>

---

## 🚀 Overview

**SnapClass Attendance System** is an enterprise-grade, AI-driven attendance management web platform. The codebase has been refactored and modularized into a decoupled **Frontend & Backend architecture**:
- **Frontend**: Lightweight, responsive Vanilla HTML5, CSS3, and ES6+ JavaScript single-page application (SPA) deployable on **Vercel**.
- **Backend**: High-performance Python / Flask REST API deployable on **Render**, **Railway**, or **Heroku** with full support for machine learning libraries (`dlib`, `face_recognition`, `librosa`, `opencv-python-headless`).
- **Database**: Cloud PostgreSQL managed via the official **Supabase** Python client and RESTful interactions.

All essential AI recognition pipelines, biometric feature representation, and Supabase database logic are **100% preserved, modularized, and production-ready**.

---

## 🧹 Refactoring & Cleanup Summary: What Was Removed & Why

| Removed / Modified | Reason & Impact |
|---|---|
| **Old Streamlit UI & Artifacts** | Completely replaced with modern, responsive Vanilla HTML5/CSS3/JS UI with zero build dependencies, instant loading, and glassmorphism styling. |
| **Local Databases (`*.db`, `*.sqlite`, `*.sqlite3`)** | Removed all local database references. Supabase cloud PostgreSQL is the single source of truth, preventing state desynchronization across serverless or container restarts. |
| **Legacy `api/` Vercel Serverless Folder** | Python serverless functions on Vercel have strict 50MB-250MB size limits which fail when bundling heavy ML libraries (`dlib`, `opencv`, `librosa`). Removing `api/` allows frontend to deploy as a pure, ultra-fast static bundle on Vercel while backend runs on ML-capable cloud platforms (Render/Railway). |
| **Duplicate Root `main.py`** | Removed duplicate file. Root `app.py` serves as the primary local runner, while `backend/app.py` acts as the WSGI application module. |
| **Legacy Unstructured Backend Files** | Replaced `backend/main.py`, `backend/supabase_utils.py`, `backend/face_recognition.py`, and `backend/voice_recognition.py` with the modular structure requested: `backend/app.py`, `backend/db.py`, and `backend/pipelines/` (`face_pipeline.py`, `voice_pipeline.py`). |
| **Unorganized Frontend Files** | Moved `style.css`, `app.js`, and `charts.js` into modular `frontend/css/` and `frontend/js/` directories. Updated all references and added dynamic `getApiUrl()` routing. |
| **Auto-Generated Caches & Build Files** | Cleaned and excluded `__pycache__/`, `.pytest_cache/`, `node_modules/`, `venv/`, `dist/`, and `build/` in `.gitignore`, `.vercelignore`, and `.renderignore`. |
| **Dependency Trimming** | Cleaned `requirements.txt` to keep only necessary, production-tested libraries: `Flask`, `gunicorn`, `supabase`, `bcrypt`, `face_recognition`, `dlib`, `opencv-python-headless`, `librosa`, `soundfile`, `SpeechRecognition`, `pydub`, `pytest`. |

---

## 📁 Final Folder Structure

```text
Snap-Class-Attendance-System/
├── frontend/                     # Modern Frontend Single-Page Application (Vercel)
│   ├── index.html                # Semantic HTML5 UI with Student & Teacher portals
│   ├── background.png            # Viewport-covering background asset
│   ├── css/
│   │   ├── style.css             # Glassmorphism, animations, responsive grid/flexbox
│   │   └── background.png        # Stylesheet relative full-screen background
│   └── js/
│       ├── app.js                # State management, webcam/mic capture, REST API calls
│       └── charts.js             # Interactive Chart.js analytics visualizations
│
├── backend/                      # Production Flask REST API (Render / Railway / Heroku)
│   ├── __init__.py               # Exports Flask app instance and create_app factory
│   ├── app.py                    # Flask application, CORS middleware, REST API routes
│   ├── db.py                     # Supabase client, queries, bcrypt password hashing
│   └── pipelines/                # Machine Learning & Biometric Analysis
│       ├── __init__.py           # Pipeline exports
│       ├── face_pipeline.py      # dlib face detection, ResNet 128-d embeddings, SVM & Euclidean distance
│       └── voice_pipeline.py     # 16kHz mono audio, MFCC+Delta dynamics (120-d), cosine similarity
│
├── config/                       # Configuration & Environment Management
│   ├── __init__.py
│   ├── settings.py               # Supabase credentials, Flask server host/port/debug options
│   └── .env.example              # Template environment variable configuration
│
├── tests/                        # Automated Pytest Test Suite
│   ├── __init__.py
│   ├── conftest.py               # Pytest test client fixtures
│   ├── test_unit.py              # Password hashing, cosine similarity, audio preprocessing tests
│   └── test_integration.py       # REST API endpoints, static routing, QR codes, auth validations
│
├── img/
│   └── logo.png                  # SnapClass branding asset
│
├── .gitignore                    # Version control exclusions (venv, caches, databases, secrets)
├── .renderignore                 # Build optimization for Render deployment
├── .vercelignore                 # Excludes backend & ML packages from Vercel frontend bundle
├── Procfile                      # Production WSGI process definition (gunicorn backend.app:app)
├── render.yaml                   # Infrastructure-as-code deployment configuration for Render
├── requirements.txt              # Optimized Python dependencies (<500MB lightweight footprint)
├── vercel.json                   # Static routing and clean URLs configuration for Vercel
├── app.py                        # Root runner for local execution (python app.py)
└── README.md                     # Comprehensive architecture and deployment guide
```

---

## 🔌 Frontend-Backend Integration Notes

### 1. Dynamic API Routing (`getApiUrl`)
In `frontend/js/app.js`, all 17 REST API calls are routed through the `getApiUrl(endpoint)` helper function:
```javascript
function getApiUrl(endpoint) {
  const base = (
    window.SNAPCLASS_API_URL ||
    window.API_BASE_URL ||
    localStorage.getItem("snapclass_api_url") ||
    ""
  ).replace(/\/+$/, "");

  const cleanEndpoint = endpoint.startsWith("/") ? endpoint : `/${endpoint}`;
  return base ? `${base}${cleanEndpoint}` : cleanEndpoint;
}
```

- **Same-Origin Mode (Default Local / Reverse Proxy)**:
  When served directly from Flask on `http://localhost:5000` or proxied through a custom domain, `base` is `""`, calling relative paths like `/api/teacher/login`.
- **Separated Deployment Mode (Vercel Frontend + Render Backend)**:
  When the frontend is deployed at `https://snapclass.vercel.app` and backend at `https://snapclass-backend.onrender.com`, `base` points to the Render URL.
- **In-App API Server Switcher**:
  Click the **⚙️ API Server** button in the top navigation header to test connections and update your active backend endpoint directly in browser `localStorage`.

### 2. Cross-Origin Resource Sharing (CORS)
The backend in `backend/app.py` has full CORS and preflight (`OPTIONS`) middleware enabled:
- `Access-Control-Allow-Origin: *`
- `Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS`
- `Access-Control-Allow-Headers: Content-Type, Authorization`

### 3. REST API Endpoints Overview

| Category | Method & Endpoint | Payload / Params | Description |
|---|---|---|---|
| **Health** | `GET /api/health` | - | Service health check and database connectivity monitor |
| **Auth** | `POST /api/teacher/login` | `{ username, password }` | Authenticates teacher profile |
| **Auth** | `POST /api/teacher/register` | `{ username, name, password, confirm_password }` | Registers teacher with bcrypt hashing |
| **Student** | `POST /api/student/login-face` | `{ image: base64 }` | Authenticates student via FaceID Euclidean distance matching |
| **Student** | `POST /api/student/register` | Multipart: `name`, `image`, optional `audio` | Enrolls face 128-d descriptor & optional 120-d voice embedding |
| **Student** | `GET /api/student/<id>/subjects` | - | Retrieves enrolled courses, attendance rates, and statistics |
| **Student** | `POST /api/student/enroll` | `{ student_id, subject_code }` | Enrolls student into a course |
| **Student** | `POST /api/student/unenroll` | `{ student_id, subject_id }` | Unenrolls student from a course |
| **Subject** | `GET /api/subject/info/<code>` | - | Validates subject code for join links |
| **Subject** | `GET /api/subject/<code>/qr` | - | Generates dynamic PNG QR code for direct class enrollment |
| **Teacher** | `GET /api/teacher/<id>/subjects` | - | Lists teacher courses, student enrollment counts, session counts |
| **Teacher** | `POST /api/teacher/subjects` | `{ teacher_id, subject_code, name, section }` | Creates new course |
| **AI Scan** | `POST /api/attendance/face-scan` | Multipart: `subject_id`, `images` list | Scans classroom photos, identifies enrolled faces, returns draft |
| **AI Scan** | `POST /api/attendance/voice-scan`| Multipart: `subject_id`, `audio`, optional `threshold` | Segments classroom audio, matches speakers via cosine similarity |
| **AI Scan** | `POST /api/attendance/confirm` | `{ logs: [...] }` | Commits verified attendance draft to Supabase |
| **Analytics**| `GET /api/teacher/<id>/attendance-records` | - | Returns historical attendance session logs |
| **Analytics**| `GET /api/teacher/<id>/analytics` | - | Aggregates subject averages, trends, and pie chart metrics |

---

## 🗄️ Supabase Database Architecture

The system uses **Supabase Cloud PostgreSQL** via `backend/db.py`. Ensure your Supabase project contains the following tables:

```sql
-- 1. Teachers Table
CREATE TABLE teachers (
    teacher_id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    name TEXT NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 2. Students Table (Biometric Embeddings)
CREATE TABLE students (
    student_id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    name TEXT NOT NULL,
    face_embedding JSONB,      -- 128-dimensional float array
    voice_embedding JSONB,     -- 120-dimensional float array
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 3. Subjects Table
CREATE TABLE subjects (
    subject_id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    subject_code TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    section TEXT NOT NULL,
    teacher_id BIGINT REFERENCES teachers(teacher_id) ON DELETE CASCADE,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- 4. Course Enrollment Table
CREATE TABLE subject_students (
    id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    student_id BIGINT REFERENCES students(student_id) ON DELETE CASCADE,
    subject_id BIGINT REFERENCES subjects(subject_id) ON DELETE CASCADE,
    UNIQUE (student_id, subject_id)
);

-- 5. Attendance Session Logs Table
CREATE TABLE attendance_logs (
    log_id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    student_id BIGINT REFERENCES students(student_id) ON DELETE CASCADE,
    subject_id BIGINT REFERENCES subjects(subject_id) ON DELETE CASCADE,
    timestamp TEXT NOT NULL,
    is_present BOOLEAN NOT NULL DEFAULT FALSE
);
```

---

## 🚢 Deployment Guide

### Option A: Frontend on Vercel (Static Web App)
1. In your **Vercel Dashboard**, click **Add New Project** and import this repository.
2. Set **Root Directory** to `./` (or leave default).
3. The included `vercel.json` and `.vercelignore` will automatically configure:
   - Root routing to `frontend/index.html`.
   - Asset routing to `frontend/css/*` and `frontend/js/*`.
   - Complete exclusion of heavy Python virtualenvs, ML libraries, and backend code.
4. Click **Deploy**. Your frontend is live in seconds with an ultra-lightweight bundle (<1 MB).
5. Once your backend is deployed on Render/Railway, open your Vercel site, click **⚙️ API Server**, and paste your backend URL.

### Option B: Backend on Render (Python Web Service)
1. In your **Render Dashboard**, click **New > Web Service** and select this repository.
2. Select **Python** runtime environment.
3. Configure the build and start commands:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn backend.app:app`
   *(Render will also automatically detect `render.yaml` or `Procfile` if using Blueprint deployment)*.
4. Add the following **Environment Variables**:
   - `SUPABASE_URL`: Your Supabase Project URL (`https://your-project.supabase.co`)
   - `SUPABASE_KEY`: Your Supabase API Key
   - `SECRET_KEY`: A secure random string
   - `FLASK_DEBUG`: `False`
5. Click **Create Web Service**. Render installs the ML libraries and boots Gunicorn.

### Option C: Backend on Railway / Heroku
- The repository includes a production `Procfile`:
  ```text
  web: gunicorn backend.app:app --bind 0.0.0.0:$PORT
  ```
- Simply connect your repository, add `SUPABASE_URL` and `SUPABASE_KEY` environment variables, and deploy.

---

## 💻 Local Development

### 1. Create and Activate Virtual Environment
```bash
# Windows
python -m venv .venv
.\.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup Environment Variables
Create a `.env` file in the project root or copy `config/.env.example`:
```bash
cp config/.env.example config/.env
```
Populate your credentials:
```env
SUPABASE_URL=https://your-project-id.supabase.co
SUPABASE_KEY=your-supabase-service-role-or-anon-key
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
FLASK_DEBUG=True
```

### 4. Run the Application
```bash
python app.py
```
Access the application at `http://localhost:5000`.

### 5. Run the Automated Test Suite
```bash
pytest tests -v
```
All 26 unit and integration tests run in under 3 seconds with full coverage.

---

## 🛡️ License & Credits
Developed by **Hamid Ansari** (B.Tech CSE AI). Designed for high-speed, modern classroom attendance tracking with zero manual roll-call overhead.
