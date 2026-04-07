# Folder Structure Guidelines

This document defines the highly modular, easily scalable directory layout for both the Frontend (Next.js/React) and Backend (FastAPI) codebases.

---

## 1. Backend Structure (FastAPI)

The backend follows a service-oriented structure designed to keep routing logic separate from business logic, ensuring it stays clean even when complex Gemini integrations are added.

```text
backend/
├── src/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py          # API route definitions (e.g., @app.post("/analyze"))
│   ├── core/
│   │   ├── config.py          # Environment variables and app configuration
│   │   ├── exceptions.py      # Custom error handling classes
│   ├── models/
│   │   ├── __init__.py
│   │   ├── schemas.py         # Pydantic data models (ResumeInputModel, ImpactModel, etc.)
│   ├── services/
│   │   ├── analyzer.py        # Logic for bias scoring and feature extraction
│   │   ├── explainer.py       # (Future) Core integration logic framing prompts for Gemini
│   ├── utils/
│   │   ├── logger.py          # Custom logging configurations
│   └── main.py                # App entrypoint & middleware configuration (CORS)
├── tests/
│   ├── test_analyze.py        # Unit tests for the analyzer pipeline
│   └── test_explain.py        # Unit tests for the explain pipeline
├── .env.example               # Example local variables
└── requirements.txt           # Python dependencies
```

---

## 2. Frontend Structure (Next.js / React)

The frontend uses a feature-based scale structure allowing developers to isolate UI generic components from domain-specific (feature) components.

```text
frontend/
├── public/                    # Static assets like images/icons
├── src/
│   ├── app/                   # Next.js App Router (Pages & Layouts)
│   │   ├── layout.tsx         # Global layout (Navbars/Footers)
│   │   ├── page.tsx           # Dashboard dashboard
│   │   └── analyze/
│   │       └── page.tsx       # The specific analysis view
│   ├── components/
│   │   ├── ui/                # Dumb presentation components (Button, Modal, Input)
│   │   ├── features/          # Smart domain components (ResumeUploadForm, BiasImpactChart)
│   │   └── layout/            # Layout wrappers (Sidebar, Container)
│   ├── hooks/
│   │   └── useAnalyze.ts      # Custom react hooks managing local state
│   ├── services/
│   │   └── api.ts             # Centralized fetch wrapper & Endpoint functions
│   ├── types/
│   │   └── index.ts           # Shared TypeScript models perfectly aligned with Pydantic
│   └── utils/
│       └── helpers.ts         # Math generic helpers, formatters
├── postcss.config.mjs
├── tailwind.config.ts         # Global visual styles
├── tsconfig.json
└── package.json
```
