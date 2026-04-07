# FairSight AI - System Design & API Contracts

This system architecture is designed for a fast-paced hackathon. It prioritizes modularity, strict API contracts, and integration safety so frontend and backend developers can work completely decoupled.

## 1. High-Level Architecture
- **Frontend:** Next.js / React (or Vue). Focuses entirely on rendering components and passing user input.
- **Backend:** Python (FastAPI/Flask) or Node.js (Express). Acts as a stateless API providing the business logic.
- **Database/Persistence:** **None.** All analysis is request-scoped. No database setup is needed.
- **Gemini AI Readiness:** The `/api/v1/analyze-impact` backend endpoint is specifically designated as the integration point for Gemini. It will consume system metrics and translate them into human-readable text.

## 2. Shared Integration Rules (Strict)
To prevent breaking changes and ensure front/back compatibility, rely on these 3 strict rules:
1. **Casing:** All JSON keys across requests and responses **MUST** be `camelCase` (no `snake_case`).
2. **Predictable Types:** Arrays must never be `null`; return an empty block `[]` if no items exist. Strings must consistently prevent empty types unless intended.
3. **Standard Response Shell:** **ALL** endpoints must return this exact envelope format:
   ```json
   {
     "success": true, // boolean
     "data": {},      // object | array | null
     "error": null    // string | null
   }
   ```

## 3. Directory Structure (Monorepo)
```text
fairsight-ai/
├── frontend/                 # Client Application
│   ├── src/
│   │   ├── components/       # UI elements (e.g., BiasChart)
│   │   ├── services/         # API fetching clients
│   │   ├── types/            # Shared TypeScript data models
│   │   └── pages/            # View routing
├── backend/                  # API Application
│   ├── src/
│   │   ├── routes/           # Endpoint controllers
│   │   ├── models/           # Data schemas (Pydantic / Zod)
│   │   └── services/         # Dummy ML logic & future Gemini calls
└── docs/                     # Shared documentation (like this file)
```

## 4. Data Models

Establishing uniform data models ensures both sides build identical schemas.

### A. BiasSimulationRequest
**Used In:** POST `/api/v1/simulate` Request.
- `datasetName` (string, required): Target data identifier (e.g., "hrHiringV1").
- `sensitiveAttributes` (array of strings, required): Features to test (e.g., `["gender", "race"]`).
- `modelType` (string, required): Model algorithm used (e.g., "randomForest").

### B. BiasMetrics
**Used In:** Various responses/requests for mathematical core stats.
- `disparateImpactRatio` (number, required): Selection rate ratio between lowest/highest groups.
- `demographicParityDiff` (number, required): Absolute variance in positive prediction rates.

### C. VisualDataPoint
**Used In:** Frontend charting for direct UI translation.
- `group` (string, required): The targeted demographic segment (e.g., "Female").
- `acceptanceRate` (number, required): Statistical win-rate mapped 0.0 to 1.0 (e.g., 0.33).

### D. ImpactReport
**Used In:** Output of Gemini integrations explaining the impact.
- `riskLevel` (string, required): Threat value classification ("LOW", "MEDIUM", "HIGH").
- `impactSummary` (string, required): Analytical text.
- `recommendedActions` (array of strings, required): Tangible steps. Reverts to `[]` if none.

---

## 5. API Contracts

### Endpoint 1: Simulate Bias
Returns the mathematical bias footprint of a specific dataset along with component-ready chart data.

*   **URL:** `/api/v1/simulate`
*   **Method:** `POST`

**Request Body:**
```json
{
  "datasetName": "hrHiringV1",
  "sensitiveAttributes": ["gender", "race"],
  "modelType": "randomForest"
}
```

**Response Payload (200 OK):**
```json
{
  "success": true,
  "data": {
    "metrics": {
      "disparateImpactRatio": 0.75,
      "demographicParityDiff": -0.12
    },
    "visualData": [
      { "group": "Male", "acceptanceRate": 0.45 },
      { "group": "Female", "acceptanceRate": 0.33 }
    ],
    "message": "Moderate bias detected against Female group."
  },
  "error": null
}
```

### Endpoint 2: Generate Impact Analysis (Gemini Context Placeholder)
Passes the detected bias levels into an analysis pipeline. During the hackathon, the backend will parse the structured `metrics` format, attach it to an internal prompt representing the `domainContext`, and submit it to Gemini, finally returning structured advice. 

*   **URL:** `/api/v1/analyze-impact`
*   **Method:** `POST`

**Request Body:**
```json
{
  "metrics": {
    "disparateImpactRatio": 0.75,
    "demographicParityDiff": -0.12
  },
  "domainContext": "hiringAndRecruitment"
}
```

**Response Payload (200 OK):**
```json
{
  "success": true,
  "data": {
    "riskLevel": "HIGH",
    "impactSummary": "At the current impact ratio of 0.75, approximately 120 qualified female candidates will be unjustly rejected annually, exposing the company to high compliance risks.",
    "recommendedActions": [
      "Re-sample training dataset to balance gender representation.",
      "Remove proxy variables from the feature set."
    ]
  },
  "error": null
}
```
