# API Contract Specification

This document serves as the absolute source of truth for the API layer between Frontend and Backend. Both systems MUST adhere strictly to these defined payloads without modification. All endpoints follow a standard envelope to eliminate integration issues.

## Standard Error & Success Envelope
Every single endpoint MUST return this outer shell. The actual endpoint payloads live uniquely within the `data` key.

```json
{
  "success": true,   // Boolean (true if 200/20x, false otherwise)
  "data": {},        // Object or Array (null solely if success is false)
  "error": null      // String describing the error if success is false
}
```

---

## 1. POST `/api/v1/analyze`

**Purpose**: 
Ingests dataset configuration, runs mathematical bias calculations, and returns structured metrics alongside visual data suitable for immediate frontend charting.

### Input JSON (Request Body)
```json
{
  "datasetName": "hr_hiring_v1",       // String: Unique identifier for dataset
  "sensitiveAttributes": ["gender"],   // Array of Strings: Features being tested for bias
  "modelType": "randomForest"          // String: Algorithm used
}
```

### Output JSON (`data` field)
```json
{
  "metrics": {
    "disparateImpactRatio": 0.75,      // Number: Ratio between minority/majority success rates
    "demographicParityDiff": -0.12     // Number: Absolute difference in selection rates
  },
  "visualData": [
    {
      "group": "Male",                 // String: Target demographic
      "acceptanceRate": 0.45           // Number: 0.0 -> 1.0 representing positive outcomes
    },
    {
      "group": "Female",               // String: Target demographic
      "acceptanceRate": 0.33           // Number: 0.0 -> 1.0 representing positive outcomes
    }
  ],
  "message": "Bias detected"           // String: Short context
}
```

---

## 2. POST `/api/v1/explain`

**Purpose**: 
The Gemini integration point. Takes the mathematical output derived from `/analyze`, injects it into a Gemini prompt alongside domain context, and returns a human-readable impact summary and actionable fixes. The frontend consumes this directly without data transformation.

### Input JSON (Request Body)
```json
{
  "metrics": {
    "disparateImpactRatio": 0.75,      // Number: Taken exactly from the /analyze response
    "demographicParityDiff": -0.12     // Number: Taken exactly from the /analyze response
  },
  "domainContext": "hiring"            // String: Contextual string used to guide Gemini's language
}
```

### Output JSON (`data` field)
```json
{
  "riskLevel": "HIGH",                 // String: "LOW", "MEDIUM", "HIGH" or "CRITICAL"
  "impactSummary": "At the current impact ratio of 0.75, approximately 120 qualified female candidates will be unjustly rejected annually.", // String: Narrative output from Gemini
  "recommendedActions": [              // Array of Strings: Bullet-point advice (Cannot be null, use [] if empty)
    "Re-sample training dataset to balance representation.",
    "Remove proxy variables from the feature set."
  ]
}
```
