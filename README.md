# ClinaraAI

## Clinical Intelligence Platform for Multi-Disease Risk Support

ClinaraAI is a clinical decision support platform that brings together structured patient data, imaging workflows, machine learning risk models, explainable AI, and generated clinical summaries. The system is built for patient intake, clinician review, institutional monitoring, and assisted report generation.

This project is maintained by **somehowliving**.

<div align="center">

[![Status: Research Ready](https://img.shields.io/badge/Status-Research--Ready-blue?style=for-the-badge&logo=googlescholar&logoColor=white)](#)
[![Python 3.11+](https://img.shields.io/badge/Core-Python_3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI 0.110](https://img.shields.io/badge/API-FastAPI_0.110-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React 19.2](https://img.shields.io/badge/UI-React_19.2_|_Vite_7.2-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

</div>

---

## System Architecture

ClinaraAI uses a three-layer architecture: a React/Vite client, a FastAPI backend, and a coordinated AI inference layer. The backend handles authentication, documents, consultations, analytics, and persistence. The AI layer routes requests across disease-specific agents and combines their outputs into explainable summaries.

```mermaid
graph TD
    classDef frontend fill:#61DAFB,stroke:#000,stroke-width:2px,color:#000
    classDef backend fill:#009688,stroke:#000,stroke-width:2px,color:#fff
    classDef ai fill:#4f46e5,stroke:#000,stroke-width:2px,color:#fff
    classDef database fill:#336791,stroke:#000,stroke-width:2px,color:#fff
    classDef external fill:#FF9900,stroke:#000,stroke-width:2px,color:#000

    subgraph Client_Layer ["Client Interfaces"]
        UI_Pat["Patient Dashboard"]:::frontend
        UI_Doc["Clinician Workspace"]:::frontend
        UI_Admin["Institutional Dashboard"]:::frontend
        UI_Chat["Kira A.I. Chat Interface"]:::frontend
        UI_3D["3D Anatomy Viewer"]:::frontend
    end

    subgraph API_Gateway ["Backend Layer"]
        API_Auth["Auth & JWT Router"]:::backend
        API_Doc["Document & PDF Router"]:::backend
        API_Ana["Analytics & Alerts Router"]:::backend
        API_Consult["Human Consultations & WebSockets"]:::backend
    end

    subgraph Orchestration ["AI Orchestration"]
        Coord_Exec["Executor Engine"]:::ai
        Coord_Cross["Cross-Intelligence Engine"]:::ai
        Coord_Explain["Explainability Engine"]:::ai
        Coord_Agg["Synthesis Aggregator"]:::ai
    end

    subgraph ML_Nodes ["Specialized AI Agents"]
        Agent_Kira["Kira Conversational Agent"]:::ai
        Agent_CV["Brain Tumor CV Agent"]:::ai
        Agent_Heart["Cardiovascular Agent"]:::ai
        Agent_Metabolic["Metabolic/Diabetes Agent"]:::ai
        Agent_Renal["Renal/Kidney Agent"]:::ai
        Agent_Hepatic["Hepatic/Liver Agent"]:::ai
    end

    subgraph Data_Services ["Persistence & External APIs"]
        DB[(PostgreSQL Store)]:::database
        Cache[(Runtime State)]:::database
        LLM_Gemini["Google Gemini API"]:::external
        LLM_Groq["Groq / Llama"]:::external
    end

    UI_Pat -->|REST/WS| API_Gateway
    UI_Doc -->|REST/WS| API_Gateway
    UI_Admin -->|REST/WS| API_Gateway
    UI_Chat -->|WebSocket| API_Gateway
    UI_3D -->|REST| API_Doc

    API_Auth -.->|Auth/Read/Write| DB
    API_Doc -.->|Read/Write| DB
    API_Consult -.->|State| Cache
    API_Gateway -->|Routing| Orchestration

    Coord_Exec --> Agent_Kira
    Coord_Exec --> Agent_CV
    Coord_Exec --> Agent_Heart
    Coord_Exec --> Agent_Metabolic
    Coord_Exec --> Agent_Renal
    Coord_Exec --> Agent_Hepatic

    Agent_Kira -->|NLP| LLM_Groq
    Agent_Kira -->|Vision| LLM_Gemini

    Agent_CV --> Coord_Explain
    Agent_Heart --> Coord_Explain
    Agent_Metabolic --> Coord_Explain
    Agent_Renal --> Coord_Explain
    Agent_Hepatic --> Coord_Explain

    Coord_Explain --> Coord_Agg
    Coord_Agg -->|SOAP/PDF| API_Gateway
```

## Clinical Flow

```mermaid
sequenceDiagram
    autonumber
    actor Patient
    participant Interface as Kira A.I. / Web UI
    participant Backend as FastAPI Gateway
    participant Coord as AI Orchestrator
    participant ML as Specialized AI Nodes
    participant LLM as Generative Synthesis
    participant DB as PostgreSQL
    actor Clinician

    Patient->>Interface: Enter symptoms or upload medical documents
    Interface->>Backend: Send secure assessment payload
    Backend->>Coord: Start assessment request
    Coord->>DB: Retrieve patient context
    par Imaging inference
        Coord->>ML: MRI/image payload
    and Structured inference
        Coord->>ML: Vitals, labs, and history
    end
    ML-->>Coord: Risk probabilities and feature signals
    Coord->>Coord: Explainability processing
    Coord->>LLM: Structured clinical context
    LLM-->>Coord: SOAP summary and recommendations
    Coord->>Backend: Return aggregated result
    Backend->>DB: Store consultation and report
    alt Critical risk
        Backend-->>Clinician: Real-time alert
    else Routine risk
        Backend-->>Clinician: Queue update
    end
    Clinician->>Interface: Review evidence, notes, and recommendations
```

## Core Capabilities

1. **Role-based access** for patients, clinicians, and institutional administrators.
2. **Parallel disease-risk inference** across brain tumor, heart, diabetes, stroke, kidney, and liver workflows.
3. **Explainable AI support** using SHAP-style feature attribution where supported by the model path.
4. **Generated clinical summaries** that organize assessment outputs into SOAP-style documentation.
5. **Real-time workflows** through WebSocket alerts, consultation queues, and telemedicine-oriented screens.
6. **Document support** for uploads, generated reports, and clinical PDF output.

## Diagnostic Evaluation

| Clinical Node       | Methodology             | Accuracy  | Precision | Recall   | F1-Score | AUC-ROC  |
| :------------------ | :---------------------- | :-------- | :-------- | :------- | :------- | :------- |
| **Brain Tumor**     | EfficientNet-B0         | **99.7%** | **0.99**  | **0.99** | **0.99** | **1.00** |
| **Metabolic**       | XGBoost                 | 89.1%     | 0.88      | 0.91     | 0.89     | 0.93     |
| **Cardiovascular**  | Random Forest Ensemble  | 87.3%     | 0.85      | 0.89     | 0.87     | 0.91     |
| **Cerebrovascular** | Gradient Boosting       | 85.7%     | 0.83      | 0.87     | 0.85     | 0.89     |
| **Renal**           | Logistic Regression     | 86.5%     | 0.84      | 0.88     | 0.86     | 0.90     |
| **Hepatic**         | SVM Classifier          | 84.2%     | 0.81      | 0.86     | 0.83     | 0.87     |

The brain tumor model includes a documented bias and fit review with a low observed generalization gap. See [Bias & Fit Analysis](docs/BIAS_AND_FIT_ANALYSIS_GUIDE.md) for the validation notes and recommended follow-up checks.

## Kira A.I.

Kira A.I. is the conversational layer inside ClinaraAI. It helps with first-touch symptom capture, triage-style conversation, intent extraction, and appointment-oriented flows. ClinaraAI remains the broader platform that coordinates structured models, dashboards, reports, and institutional workflows.

| Area | ClinaraAI Platform | Kira A.I. |
| :--- | :--- | :--- |
| Primary role | Clinical intelligence and risk orchestration | Conversational patient interaction |
| Core logic | ML, CV, rules, and explainability | LLM-backed dialogue |
| Outputs | Risk matrices, SOAP notes, PDFs, dashboards | Natural language guidance and intake |
| Main users | Clinicians, patients, administrators | Patients and intake workflows |

## Technology Stack

| Layer | Technologies |
| :--- | :--- |
| Backend | Python 3.11, FastAPI, SQLAlchemy, PostgreSQL |
| AI/ML | Scikit-learn, PyTorch, OpenCV, SHAP |
| Frontend | React, Vite, Tailwind CSS, Zustand |
| UI/Visualization | Radix UI, Framer Motion, React Three Fiber, Recharts |
| LLM/Orchestration | Groq, Google Gemini, WebSockets, JWT |

## Local Setup

```bash
git clone https://github.com/somehowliving/clinara-ai.git
cd clinara-ai

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

python -m backend.init_db
python -m backend.main
```

Open another terminal for the frontend:

```bash
cd frontend
npm install
npm run dev
```

Default local services:

- API: `http://localhost:8000`
- API docs: `http://localhost:8000/api/docs`
- Frontend: `http://localhost:5173`

## Project Structure

```text
clinara-ai/
├── backend/                    # FastAPI gateway, auth, routers, persistence
├── frontend/                   # React/Vite user interface
├── src/                        # Core AI agents, orchestration, and utilities
├── models/                     # Trained model artifacts and model cards
├── notebooks/                  # Experiments, EDA, and calibration work
├── scripts/                    # Training, validation, migration, and utility scripts
├── docs/                       # Setup, security, methodology, and demo notes
└── tests/                      # API, validation, and model tests
```

## Safety, Ethics, and Limits

ClinaraAI is a **clinical decision support tool**, not a replacement for licensed medical judgment.

1. All model outputs must be reviewed by qualified clinicians before use in care decisions.
2. Risk scores are advisory and should be interpreted with patient history, examination, and standard diagnostics.
3. High-risk predictions should be verified through appropriate clinical tests and escalation procedures.
4. Privacy, audit logging, and access controls must be configured before real patient data is used.
5. The models require ongoing validation before deployment across new populations or institutions.

## Future Scope

- Expand demographic validation and fairness reporting across age, sex, geography, and clinical subgroups.
- Add external EHR/FHIR integrations for structured hospital data exchange.
- Improve longitudinal risk tracking with patient-level trend alerts and clinician review queues.
- Add more model cards, dataset lineage notes, and reproducible training pipelines.
- Introduce production-grade observability for inference latency, drift, calibration, and alert quality.
- Support mobile-first patient workflows and offline-friendly data capture.
- Add stronger governance features for consent, data export, deletion, and administrator audit review.

## Authorship

Maintained by **somehowliving**.

- GitHub: [@somehowliving](https://github.com/somehowliving)

## Citation

```bibtex
@software{clinara_ai_2026,
  author = {somehowliving},
  title = {ClinaraAI: Clinical Intelligence Platform for Multi-Disease Risk Support},
  year = {2026},
  url = {https://github.com/somehowliving/clinara-ai}
}
```

---

<div align="center">
  <b>ClinaraAI</b><br>
  Clinical intelligence for assisted, explainable care workflows.
</div>
