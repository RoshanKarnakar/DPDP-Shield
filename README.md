# 🛡️ DPDP Shield
### AI-Powered Data Privacy & Protection Gateway

DPDP Shield is a software-based AI privacy gateway designed to detect, protect, and manage Personally Identifiable Information (PII) before sensitive data is processed by AI systems and external applications.

The project aims to provide a privacy-focused middleware layer that helps applications identify sensitive Indian personal information, mask confidential data, enforce access controls, and maintain privacy-aware audit records.

> **Project Status:** Active Development  
> **Current Focus:** Backend Engineering, PII Detection, Masking & Evaluation

---

## 🎯 Project Objectives

- Detect Indian personal and financial identifiers in text.
- Automatically mask sensitive information before further processing.
- Provide secure authentication and role-based access control.
- Build an API-based privacy gateway for AI applications.
- Evaluate detection performance using measurable metrics.
- Develop privacy-aware audit logging and data management capabilities.

## 🏗️ System Architecture

The project follows a modular monolithic backend architecture.

```text
                  CLIENT APPLICATION
                         |
                         v
                  FASTAPI BACKEND
                         |
             +-----------+-----------+
             |           |           |
             v           v           v
        Authentication  PII Engine  API Gateway
        & RBAC          & Masking   (Planned)
             |           |
             |           v
             |       PII Detection
             |           |
             |           v
             |       PII Masking
             |           |
             +-----------+
                         |
                         v
                  PostgreSQL
                         |
                         v
                 Evaluation Engine
                         |
                         v
               Benchmark JSON Report
```

## 🧰 Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL 18 |
| ORM | SQLAlchemy |
| Database migrations | Alembic |
| Database driver | Psycopg |
| Authentication | JWT |
| Password hashing | Argon2 |
| Validation | Pydantic |
| PII detection | Custom Python detection engine |
| Testing | Pytest, HTTPX |
| Code quality | Ruff |
| Version control | Git & GitHub |

## ✅ Implemented Features

### 1. Authentication & Authorization

Implemented secure user authentication and role-based access control.

Features:
- User registration.
- User login.
- JWT access token generation.
- Password hashing using Argon2.
- Protected API endpoints.
- Current-user authentication.
- Role-based authorization.
- Active/inactive user validation.

### 2. Indian PII Detection Engine

Implemented a custom detection engine for identifying Indian personal and financial information.

Currently supported entity types:

| Entity | Description |
|---|---|
| PHONE | Indian mobile numbers |
| EMAIL | Email addresses |
| PAN | PAN card identifiers |
| AADHAAR | Aadhaar-like identifiers with Verhoeff checksum validation |
| IFSC | Indian Financial System Code |
| UPI_ID | Supported UPI payment handles |
| BANK_ACCOUNT | Context-labelled bank account numbers |

Additional detection capabilities:
- Multiple PII entities in a single text.
- Entity position and character offsets.
- Sorted detection results.
- Overlapping entity resolution using priority rules.
- Context-aware suppression of certain false phone-number matches.
- PAN format validation.
- Aadhaar checksum validation.
- Bank account detection using contextual labels.

### 3. PII Masking Engine

Implemented a masking engine that replaces detected sensitive information with placeholders.

Capabilities:
- Automatic PII detection before masking.
- Replacement of sensitive values.
- Support for multiple PII entities.
- Handling of repeated entity types.
- Masked text generation.
- Entity count reporting.

Example:

**Input:**

```text
My phone number is 9876543210
and email is ashutosh@example.com
```

**Illustrative masked output:**

```text
My phone number is [PHONE_1]
and email is [EMAIL_1]
```

The API response does not expose the original unmasked text through the masking response.

### 4. PII Detection APIs

Implemented authenticated REST API endpoints.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/pii/scan` | Detect PII entities |
| POST | `/api/v1/pii/mask` | Detect and mask PII |

The scan API returns entity types and character positions rather than exposing detected raw values.

### 5. Evaluation & Benchmarking Engine

Implemented a dedicated evaluation module to measure PII detection performance.

Current benchmark:
- 26 synthetic evaluation samples.
- 17 annotated PII entities.
- 7 supported PII categories.
- Positive and negative test cases.
- Hard-positive and hard-negative test cases.
- Exact-match evaluation using entity type and character offsets.

**Current benchmark results**

| Metric | Result |
|---|---:|
| Precision | 100% |
| Recall | 100% |
| F1-score | 100% |
| False Positive Rate | 0% |
| True Positives | 17 |
| False Positives | 0 |
| False Negatives | 0 |

These results represent performance on the current synthetic benchmark only. They do not establish real-world detection accuracy.

Implemented evaluation capabilities:
- Aggregate precision calculation.
- Aggregate recall calculation.
- F1-score calculation.
- Sample-level false positive rate.
- Per-entity performance metrics.
- Individual sample evaluation.
- JSON benchmark report generation.

Generated report:

```text
backend/evaluation/reports/pii_benchmark_report.json
```

### 6. Database Integration

PostgreSQL integration is implemented using SQLAlchemy and Psycopg.

Current capabilities:
- PostgreSQL database connection.
- SQLAlchemy database engine.
- Session management.
- User model.
- Alembic database migrations.
- User password hash storage.
- User role and account status storage.

Database name:

```text
dpdp_shield
```

---

## 📁 Project Structure

```text
DPDP-Shield/
│
├── backend/
│   │
│   ├── app/
│   │   ├── api/
│   │   │   ├── auth.py
│   │   │   ├── admin.py
│   │   │   ├── database.py
│   │   │   └── pii.py
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── database.py
│   │   │   ├── dependencies.py
│   │   │   ├── security.py
│   │   │   └── token.py
│   │   │
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── user.py
│   │   │
│   │   ├── pii/
│   │   │   ├── detector.py
│   │   │   └── masker.py
│   │   │
│   │   ├── repositories/
│   │   │   └── user_repository.py
│   │   │
│   │   ├── schemas/
│   │   │   ├── auth.py
│   │   │   └── pii.py
│   │   │
│   │   ├── services/
│   │   │   └── auth_service.py
│   │   │
│   │   └── main.py
│   │
│   ├── evaluation/
│   │   ├── dataset.py
│   │   ├── evaluator.py
│   │   ├── metrics.py
│   │   ├── report.py
│   │   └── reports/
│   │       └── pii_benchmark_report.json
│   │
│   ├── migrations/
│   ├── tests/
│   │   ├── test_pii_api.py
│   │   ├── test_pii_detector.py
│   │   ├── test_pii_evaluation.py
│   │   └── test_pii_masker.py
│   │
│   ├── requirements.txt
│   ├── alembic.ini
│   └── .env.example
│
├── .gitignore
└── README.md
```

*The structure above shows the main implemented modules; individual files may evolve as development continues.*

---

## ⚙️ Installation & Setup

### Prerequisites

Install the following:

- Python 3.14.7 or compatible Python environment.
- PostgreSQL 18.
- Git.
- Visual Studio Code.

### 1. Clone the repository

```bash
git clone https://github.com/RoshanKarnakar/DPDP-Shield.git

cd DPDP-Shield
```

### 2. Create and activate a virtual environment

```powershell
cd backend

python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file inside the `backend` directory.

```env
APP_NAME=DPDP Shield
APP_VERSION=1.0.0
DEBUG=True
API_PREFIX=/api/v1

DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/dpdp_shield

JWT_SECRET_KEY=YOUR_SECRET_KEY
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Generate a strong JWT secret locally:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Replace the placeholder with the generated secret.

**Important:** Never commit `.env` or expose database credentials and JWT secrets.

### 5. Create the PostgreSQL database

Open PostgreSQL:

```powershell
psql -U postgres -h localhost -p 5432
```

Create the database:

```sql
CREATE DATABASE dpdp_shield;
```

### 6. Run database migrations

From the `backend` directory:

```powershell
alembic upgrade head
```

### 7. Start the backend server

```powershell
uvicorn app.main:app --reload
```

Backend server:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 🧪 Running Tests

Run the complete test suite from the `backend` directory:

```powershell
pytest -v
```

Run individual test modules:

```powershell
pytest tests/test_pii_detector.py -v

pytest tests/test_pii_masker.py -v

pytest tests/test_pii_api.py -v

pytest tests/test_pii_evaluation.py -v
```

**Latest verified test results:**

```text
37 passed, 1 warning in 1.46s
```

The warning concerns Starlette's use of HTTPX through its test client and is non-blocking.

## 📊 Generate the PII Benchmark Report

From the backend directory:

```powershell
python -c "from evaluation.report import save_benchmark_report; print('Report saved:', save_benchmark_report())"
```

The generated report is saved at:

```text
evaluation/reports/pii_benchmark_report.json
```

It contains:
- Dataset summary.
- Overall evaluation metrics.
- Per-entity metrics.
- Individual sample evaluation results.
- Report generation timestamp.

---

## 🚀 Upcoming Development Roadmap

The following features are planned and are not yet represented as completed functionality.

| Module | Planned functionality | Status |
|---|---|---|
| Advanced PII Detection | Context-aware names and Indian address detection | Planned |
| AI API Gateway | Privacy middleware between applications and LLM APIs | Planned |
| Consent Management | Consent records and purpose-based policies | Planned |
| Audit Logging | Privacy-aware activity and access logs | Planned |
| Data Erasure | Controlled deletion workflows | Planned |
| Admin Dashboard | React-based privacy management interface | Planned |
| Advanced Evaluation | Larger and more diverse adversarial datasets | Planned |
| Deployment | Docker and CI/CD pipeline | Planned |

## 🔐 Security & Privacy Principles

DPDP Shield is being developed around the following principles:

- Minimize exposure of sensitive information.
- Never store plaintext passwords.
- Use authenticated and authorized API access.
- Avoid exposing raw PII unnecessarily in API responses.
- Keep secrets outside version control.
- Use synthetic data for development and benchmarking.
- Design audit mechanisms to avoid recording sensitive raw values.

The project is a development prototype inspired by India's Digital Personal Data Protection framework. It is not currently a certified or legally compliant DPDP solution.

## 🛠️ Development Workflow

The project uses a feature-branch Git workflow.

Example:

```bash
git switch main

git pull origin main

git switch -c feature/new-feature

git add .

git commit -m "feat: describe new feature"

git push -u origin feature/new-feature
```

Create a Pull Request on GitHub and merge it into `main` after review.

## 👨‍💻 Project Repository

**GitHub:**  
https://github.com/RoshanKarnakar/DPDP-Shield

## 📌 Current Project Milestone

**Completed:** Backend foundation, authentication and RBAC, Indian PII detection, PII masking, and automated PII evaluation benchmark.

**Next focus:** Improve PII detection coverage and robustness before integrating the AI API Gateway.

---

*DPDP Shield — Building privacy-aware AI applications through secure backend engineering.*