# DPDP Shield
### AI-Powered Data Privacy & Protection Gateway

DPDP Shield is a software-based privacy gateway designed to detect and mask Personally Identifiable Information (PII) before sensitive data is processed by AI systems and external applications.

The project focuses on Indian PII detection, secure API access, and privacy-aware data processing.

## Architecture

```text
Client Application
       |
       v
 FastAPI Backend
       |
       +---- Authentication & RBAC
       |
       +---- PII Detection Engine
       |          |
       |          v
       |      PII Masking
       |
       +---- Evaluation Engine
       |
       v
   PostgreSQL
```

## Tech Stack

| Layer | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL 18 |
| ORM & Migrations | SQLAlchemy, Alembic |
| Authentication | JWT, Argon2 |
| Validation | Pydantic |
| Testing | Pytest, HTTPX |
| Version Control | Git, GitHub |

## Implemented Features

**1. Authentication & RBAC**
- User registration and login.
- JWT-based authentication.
- Argon2 password hashing.
- Role-based endpoint authorization.

**2. Indian PII Detection**

Currently supports:

- Phone numbers and email addresses.
- PAN and Aadhaar identifiers.
- IFSC codes and supported UPI handles.
- Context-labelled bank account numbers.

Includes format/checksum validation, contextual filtering, entity prioritization, and character-offset tracking.

**3. PII Masking**
- Automatic detection and replacement of sensitive values.
- Multiple and repeated entity handling.
- Masked API responses without returning original raw text.

**4. REST APIs**

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/pii/scan` | Detect PII |
| POST | `/api/v1/pii/mask` | Detect and mask PII |

**5. Evaluation & Benchmarking**
- Synthetic dataset containing 26 samples and 17 annotated entities.
- Exact-match evaluation.
- Precision, recall, F1-score and sample-level FPR.
- Per-entity metrics.
- Automated tests and JSON report generation.

Current synthetic benchmark:

| Metric | Result |
|---|---:|
| Precision | 100% |
| Recall | 100% |
| F1-score | 100% |
| False Positive Rate | 0% |

*Results apply only to the current synthetic dataset, not real-world accuracy.*

## Project Structure

```text
DPDP-Shield/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── pii/
│   │   ├── repositories/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── evaluation/
│   │   ├── dataset.py
│   │   ├── evaluator.py
│   │   ├── metrics.py
│   │   └── report.py
│   ├── tests/
│   ├── migrations/
│   └── requirements.txt
├── .gitignore
└── README.md
```

## Setup

```powershell
git clone https://github.com/RoshanKarnakar/DPDP-Shield.git
cd DPDP-Shield/backend

python -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Configure `backend/.env` with your PostgreSQL connection URL and JWT secret, then run:

```powershell
alembic upgrade head
uvicorn app.main:app --reload
```

API documentation: `http://127.0.0.1:8000/docs`

## Testing

Run the complete backend test suite:

```powershell
pytest -v
```

Latest verified result:

```text
37 passed, 1 warning
```

## Roadmap

- Advanced contextual PII detection, including names and Indian addresses.
- AI API Gateway and LLM integration.
- Consent and purpose-based policy enforcement.
- Privacy-aware audit logging.
- Data erasure workflows.
- React-based administration dashboard.
- Expanded adversarial evaluation dataset.

## Repository

[GitHub — DPDP Shield](https://github.com/RoshanKarnakar/DPDP-Shield)

**Status:** Active development — Backend foundation, authentication, PII detection, masking, and evaluation implemented.

*Building privacy-aware AI applications through secure backend engineering.*