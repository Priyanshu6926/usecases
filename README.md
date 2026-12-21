# HeatAware AI — Heatwave Watch & Climate Intelligence Platform

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Vercel-success?style=for-the-badge&logo=vercel)](https://usecases-pearl.vercel.app/)
[![CI](https://img.shields.io/github/actions/workflow/status/Priyanshu6926/usecases/ci.yml?branch=main&style=for-the-badge&logo=githubactions&label=CI)](https://github.com/Priyanshu6926/usecases/actions)
[![PyTest](https://img.shields.io/badge/PyTest-70%20Passed-brightgreen?style=for-the-badge&logo=pytest)](tests/)
[![FastAPI](https://img.shields.io/badge/Microservice-FastAPI%20%7C%20Port%208001-blue?style=for-the-badge&logo=fastapi)](microservices/advisory_service.py)
[![Security](https://img.shields.io/badge/SAST%20Audit-13%2F13%20Passed%20(LOW)-green?style=for-the-badge&logo=owasp)](security_scanner.py)

A decoupled climate intelligence and heatwave early-warning platform combining **NOAA Rothfusz Heat Index** modeling, a **FastAPI** advisory microservice, and an interactive **HTML5/CSS3/ES6** monitoring portal. Developed in collaboration with **India Meteorological Department (IMD) Pune** and **K J Somaiya School of Engineering (Somaiya Vidyavihar University)**.

---

## Architecture

```text
┌──────────────────────────────────────────────────────────────────────┐
│  Presentation Layer (Vercel Static Edge: HTML5 / CSS3 / Vanilla JS)  │
│  • index.html      (Architecture & Overview)                         │
│  • dashboard.html  (Regional Forecast & Anomaly Radar)               │
│  • monitoring.html (AWS Telemetry Simulation & Heat Index)           │
│  • advisories.html (Live FastAPI Client + Offline Fallback Simulator)│
│  • research.html   (Open Telemetry Datasets & Calibration Notes)     │
└──────────────────────────────────┬───────────────────────────────────┘
                                   │ POST /api/v1/advisory/generate (JSON)
                                   ▼
┌──────────────────────────────────────────────────────────────────────┐
│  Tier 2 Microservice (FastAPI + Pydantic v2 + Docker, Port 8001)     │
│  • microservices/advisory_service.py                                 │
│  • weather_analytics.py (NOAA Rothfusz Heat Index & Risk Engine)     │
│  • Multilingual output: English (en), Hindi (hi), Marathi (mr)       │
└──────────────────────────────────────────────────────────────────────┘
```

> **Online / Offline Behavior:** When the FastAPI microservice is running locally on port `8001`, `advisories.html` fetches live computed advisories from `POST /api/v1/advisory/generate`. When hosted statically (e.g., on Vercel without the backend running), it falls back gracefully to deterministic client-side template simulation.

---

## Key Engineering Highlights

- **Core Analytics Engine (`weather_analytics.py`):** Implements temperature anomaly calculation, 4-tier heatwave risk classification, NOAA Rothfusz Heat Index regression, stakeholder advisory generation, and strict type/range validation (rejecting booleans, out-of-range humidity, and malformed telemetry).
- **Decoupled FastAPI Microservice (`microservices/advisory_service.py`):** Containerized REST API (`Dockerfile`) with Pydantic v2 validation, OpenAPI/Swagger UI (`/docs`), `/health` liveness probe, configurable `ALLOWED_ORIGINS` CORS, and multilingual (`en`, `hi`, `mr`) responses.
- **Automated Testing & Quality Engineering:**
  - **PyTest Suite (`tests/`):** **70/70 tests passing** across unit boundaries, FastAPI `TestClient` integration tests, and SQLi/XSS/type-confusion security scenarios.
  - **AST Mutation Testing (`mutation_runner.py`):** Custom AST-based mutation engine targeting `weather_analytics.py`.
  - **SAST Security Audit (`security_scanner.py`):** **13/13 checks passing (`LOW / SECURE`)** — zero hardcoded secrets, safe DOM rendering (`document.createElement` / `textContent`, zero `innerHTML` sinks), and strict input validation.
  - **CI/CD (`.github/workflows/ci.yml`):** GitHub Actions pipeline executing `pytest -v` and `security_scanner.py` on every push and PR to `main`.
  - **Performance, Usability & Analytics (`performance_tests/`, `usability_reports/`, `analysis/`):** Apache JMeter load test suite, Google Lighthouse audit runner (`run_usability_audit.py`), K-Means customer persona clustering, and Shewhart c-chart Statistical Process Control (`analysis/spc_quality_control.py`).

---

## Repository Structure

```text
usecases/
├── .github/workflows/ci.yml      # GitHub Actions CI (PyTest + SAST)
├── weather_analytics.py          # Core meteorological & NOAA Heat Index engine
├── microservices/
│   ├── advisory_service.py       # FastAPI microservice (Port 8001)
│   ├── Dockerfile                # Container build for advisory service
│   └── requirements.txt          # Microservice-only dependencies
├── tests/                        # 70 unit, API, and security tests
├── js/ & css/                    # Frontend scripts (safe DOM) and styles
├── *.html                        # 5-page web portal (Vercel root)
├── vercel.json                   # Security headers (nosniff, X-Frame-Options)
├── mutation_runner.py            # AST mutation testing runner
├── security_scanner.py           # SAST vulnerability scanner
├── run_usability_audit.py        # Google Lighthouse audit pipeline
├── performance_tests/            # Apache JMeter .jmx plan & summary scripts
├── usability_reports/            # Lighthouse JSON/HTML reports
├── analysis/                     # K-Means clustering, SPC c-chart, & datasets
├── docs/reports/                 # Academic experiment & OWASP ZAP reports
└── requirements.txt              # Full project Python dependencies
```

---

## Quickstart

### 1. Install Dependencies & Run Tests
```bash
git clone https://github.com/Priyanshu6926/usecases.git
cd usecases
pip install -r requirements.txt

# Run unit, microservice, and security tests
pytest -v

# Run SAST security scanner
python3 security_scanner.py
```

### 2. Run the FastAPI Microservice (Port 8001)
```bash
./microservices/run_service.sh
# Swagger UI: http://127.0.0.1:8001/docs
```
Or with Docker:
```bash
docker build -f microservices/Dockerfile -t heataware-advisory .
docker run -p 8001:8001 heataware-advisory
```

### 3. Run the Web Portal Locally
```bash
python3 -m http.server 3000
# Open http://localhost:3000
```

---

## Credits

- **Lead Developer:** Priyanshu Sharma ([@Priyanshu6926](https://github.com/Priyanshu6926))
- **Research & Academic Collaborators:** India Meteorological Department (IMD) Pune & Department of Information Technology, K J Somaiya School of Engineering (Somaiya Vidyavihar University).
