# FinGuard-Ledger

FinGuard-Ledger is a compact, modular Personal Finance + Expense Analytics + Fraud Alert engine.
It is intentionally designed as an end-to-end demonstration repository for CodePath AI.

## Goals
- Show clean Python package structure and service boundaries.
- Demonstrate a realistic flow: auth -> ingest -> budget analysis -> fraud checks -> reporting.
- Stay chunk-friendly for AST-based indexing and embedding pipelines.

## Project Layout

```text
finguard-ledger/
├── README.md
├── requirements.txt
└── src/
    ├── __init__.py
    ├── config.py
    ├── main.py
    ├── models/
    │   ├── __init__.py
    │   ├── account.py
    │   └── transaction.py
    ├── storage/
    │   ├── __init__.py
    │   └── ledger_repository.py
    ├── services/
    │   ├── __init__.py
    │   ├── auth_service.py
    │   ├── budget_service.py
    │   ├── fraud_detector.py
    │   └── report_service.py
    └── utils/
        ├── __init__.py
        ├── currency.py
        └── validators.py
```

## How To Run
1. Create and activate a virtual environment.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Run:
   - `python -m src.main`

## End-to-End Demo Flow
The demo run executes:
1. User registration and login token creation.
2. Account and transaction seeding.
3. Payload validation and repository ingestion.
4. Budget status and category analysis.
5. Fraud detection using amount spikes and merchant velocity rules.
6. Console and JSON-style report generation.

## Extension Ideas
- Add a REST API layer with FastAPI.
- Persist data to SQLite/PostgreSQL.
- Add unit tests and benchmark fixtures.
- Add anomaly models backed by historical datasets.

## Notes For CodePath AI
- Services are intentionally small and explicit.
- Domain models are dataclasses with focused helpers.
- Utility modules separate formatting and validation concerns.
- The repository is suitable for indexing, retrieval, and agentic refactoring demos.
