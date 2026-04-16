# CareAssist AI - Streamlit Edition

A healthcare AI showcase project built with **Streamlit + Python** for demonstrating:

- synthetic EHR ingestion
- patient visit summarization
- explainable risk insights
- evidence traceability
- audit logging
- optional LLM integration
- GitHub-friendly deployment

This project is designed for **portfolio use** and uses **synthetic patient data only**.

## Features

- Select a synthetic patient chart
- Generate a clinician-support summary
- View active issues and follow-up actions
- Review interpretable risk flags
- Inspect evidence used by the system
- View governance metadata and audit logs
- Run locally without an API key using a deterministic fallback summarizer
- Optionally connect to an OpenAI-compatible API

## Project structure

```text
careassist-streamlit/
├── app.py
├── pages/
│   ├── 1_Risk_Insights.py
│   ├── 2_Evidence_Trace.py
│   ├── 3_Audit_Log.py
│   └── 4_Architecture.py
├── src/
│   ├── ai.py
│   ├── models.py
│   ├── risk.py
│   ├── storage.py
│   └── utils.py
├── data/
│   └── patients.json
├── .streamlit/
│   └── config.toml
├── requirements.txt
├── .env.example
└── README.md
```

## Run locally

### 1) Create and activate a virtual environment

**macOS / Linux**
```bash
python -m venv .venv
source .venv/bin/activate
```

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

### 3) Optional: add API credentials

Copy `.env.example` to `.env` and set values if you want LLM output.

**macOS / Linux**
```bash
cp .env.example .env
```

**Windows PowerShell**
```powershell
copy .env.example .env
```

### 4) Run the app

```bash
streamlit run app.py
```

The app will open in your browser.

## Environment variables

```env
OPENAI_API_KEY=
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4.1-mini
```

If no key is set, the app uses a local deterministic fallback summarizer.

## Deploy with GitHub + Streamlit Community Cloud

1. Create a GitHub repo
2. Push this project to GitHub
3. Open Streamlit Community Cloud
4. Connect your GitHub repo
5. Set `app.py` as the entry point
6. Add secrets if using an API key
7. Deploy

## Suggested demo talking points

- “I used synthetic healthcare data to avoid PHI exposure.”
- “The system provides decision support, not diagnosis.”
- “Every risk flag includes evidence and rationale.”
- “The app includes governance metadata and audit logging.”
- “The design is suitable for later extension into enterprise healthcare workflows.”

## Recommended GitHub repo name

`careassist-healthcare-ai-streamlit`

## Resume bullets

- Built a healthcare AI portfolio application using **Streamlit and Python** to generate clinician-support summaries, evidence-backed risk insights, and audit-ready governance artifacts from synthetic patient records.
- Implemented interpretable healthcare decision-support logic with transparent risk rules, evidence traceability, and optional LLM-based summarization.
- Designed a GitHub-deployable AI showcase demonstrating healthcare workflow awareness, responsible AI controls, and full-stack product thinking.

## Important disclaimer

This application is for educational and portfolio purposes only. It is not a medical device and does not provide diagnosis or treatment recommendations.
