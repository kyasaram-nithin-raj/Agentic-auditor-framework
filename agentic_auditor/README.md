# Agentic-Auditor Framework

Safety & Security Framework for Human-Amplified Incident Response.

## Core Features
1. **Safety Policy Enforcement**: Validates agent actions against pre-defined safety rules.
2. **Immutable FSM State Orchestration**: Ensures agents follow a strict, auditable state machine.
3. **Proactive Anomaly Detection**: Scans for common injection attacks and state drift.
4. **Tamper-Resistant Audit Trails**: Every state transition is signed using Fernet encryption and SHA-256.
5. **Human-in-the-Loop (HITL)**: Mandatory gate for high-severity or irreversible actions.

## Architecture
- **Layer 1**: Safety Policy Layer (Pydantic models + validation)
- **Layer 2**: FSM State Layer (State machine enforcement)
- **Layer 3**: Anomaly Detection Layer (Regex + heuristic scanning)
- **Layer 4**: Deployment Layer (Docker + Compose)

## Getting Started

### Local Development
```bash
# Install dependencies
pip install -r agentic_auditor/requirements.txt

# Run the API
uvicorn agentic_auditor.app.main:app --reload
```

### Running with Docker
```bash
docker-compose up --build
```

### Running Tests
```bash
pytest agentic_auditor/tests/
```

## API Endpoints
- `POST /incidents`: Create a new security incident.
- `GET /incidents/{id}`: Get incident status and audit trail (verifies integrity).
- `POST /incidents/{id}/approve`: Manual human approval for incidents.
- `GET /health`: System health status.
