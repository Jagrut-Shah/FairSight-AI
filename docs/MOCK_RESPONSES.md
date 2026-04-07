# Final Mock JSON Responses

This document contains realistic, strictly typed JSON responses matching the API contracts mapped out in `DATA_MODELS.md` and `API_CONTRACT.md`.

Frontend developers can copy and paste these directly into their mock API services to build data-driven UI components before the backend logic is fully complete.

---

### Endpoint: `POST /api/v1/analyze`
**Scenario:** Returning the mathematical analysis of a parsed resume where bias algorithms flagged potential proxy metrics.

```json
{
  "success": true,
  "data": {
    "analysis": {
      "fairnessScore": 68.2,
      "biasDetected": true,
      "flaggedKeywords": [
        "Delta Gamma Sorority",
        "Class of 1995",
        "Wellesley College"
      ]
    }
  },
  "error": null
}
```

---

### Endpoint: `POST /api/v1/explain`
**Scenario:** Returning the qualitative Gemini explanation bridging the raw mathematical findings to real-world impact and offering remedies.

```json
{
  "success": true,
  "data": {
    "impact": {
      "riskLevel": "HIGH",
      "impactMetric": 0.18,
      "impactSummary": "The presence of these implicit demographic proxies reduces the candidate's probability of an interview callback by approximately 18%."
    },
    "explanation": {
      "explanationText": "The algorithmic parser penalized the applicant because their organizational affiliations and graduation dates act as strong implicit markers for age and gender. In the historical hiring dataset, these specific features statistically correlated with rejected profiles, causing the model to incorrectly downgrade a highly qualified candidate.",
      "mitigationSteps": [
        "Implement a blind resume parsing layer that automatically redacts university names and graduation dates prior to model grading.",
        "Remove fraternal or sorority affiliations from the feature weighting matrix.",
        "Trigger a manual human-in-the-loop review for this candidate to override the biased algorithmic penalty."
      ]
    }
  },
  "error": null
}
```

---

### Edge Case / Failure Scenario (Any Endpoint)
**Scenario:** If processing fails or data is inherently unreadable.

```json
{
  "success": false,
  "data": null,
  "error": "Failed to parse resume textual data. The provided document encoding is unsupported."
}
```
