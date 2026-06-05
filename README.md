# THE AGENTIC-AUDITOR FRAMEWORK: AUDIT ORIENTED HUMAN-AMPLIFIED INCIDENT RESPONSE
### Safety & Security Framework for Autonomous Agents

**Undergraduate Research | BVRIT Narsapur | 2025**

---

## 🚀 Overview
The **Agentic-Auditor Framework** is an autonomous security system designed to orchestrate and audit agentic workflows. It provides a tamper-resistant, multi-layered defense mechanism to ensure safety, accountability, and transparency in autonomous operations.

## 🏗️ 4-Layer Security Architecture
1.  **Safety Policy Layer**: Strict validation of agent actions against pre-defined safety principles using Pydantic v2.
2.  **Immutable FSM State Layer**: Finite State Machine orchestration that enforces strict state transitions, preventing unauthorized logic jumps.
3.  **Proactive Anomaly Detection**: Heuristic scanning for common injection threats (XSS, SQLi) and state drift detection.
4.  **Deployment & Audit Layer**: Dockerized orchestration with **Fernet-encrypted, signed audit trails** (SHA-256) for forensic accountability.

## ✨ Key Features
*   **Tamper-Proof Auditing**: Every state transition is cryptographically signed; tampering is detected immediately.
*   **Human-in-the-Loop (HITL)**: Mandatory manual approval gate for high-severity or irreversible actions.
*   **Gemini Audit Assistant**: Integrated AI chat for natural language exploration of security logs and anomalies.
*   **Performance**: High-concurrency FastAPI backend with sub-100ms response targets.

## 🛠️ Tech Stack
*   **Backend**: Python, FastAPI, Pydantic, Cryptography (Fernet)
*   **Frontend**: Streamlit, Plotly
*   **DevOps**: Docker, Docker Compose
*   **Testing**: Pytest

## 🚦 Getting Started

### 1. Installation
```bash
pip install -r agentic_auditor/requirements.txt
```

### 2. Configuration
Copy `.env.example` to `.env` and provide your keys:
```bash
cp .env.example .env
```

### 3. Run the Framework
Start the FastAPI Backend:
```bash
uvicorn agentic_auditor.app.main:app --reload
```

Start the Streamlit Web UI:
```bash
streamlit run agentic_auditor/frontend/app.py
```

## 🧪 Research Attribution
*   **Institution**: BVRIT Narsapur
*   **Department**: CSE (AI & ML)
*   **Year**: 2025
*   **Focus**: Autonomous Agent Security & Forensic Auditing

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
"# agentic-auditor-framework" 
