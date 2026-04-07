from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .models import (
    StandardResponse,
    ResumeInputModel,
    AnalyzeData,
    AnalysisResponseModel,
    ExplainData,
    ImpactModel,
    ExplanationModel
)

app = FastAPI(title="FairSight AI Mock API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Aliased to both /simulate and /analyze to match all iterations of the frontend setup
@app.post("/api/v1/simulate", response_model=StandardResponse)
@app.post("/api/v1/analyze", response_model=StandardResponse)
def analyze_resume(req: ResumeInputModel):
    data = AnalyzeData(
        analysis=AnalysisResponseModel(
            fairness_score=68.2,
            bias_detected=True,
            flagged_keywords=[
                "Delta Gamma Sorority",
                "Class of 1995",
                "Wellesley College"
            ]
        )
    )
    return StandardResponse(success=True, data=data, error=None)

# Aliased to both /analyze-impact and /explain to match all iterations of the frontend setup
@app.post("/api/v1/analyze-impact", response_model=StandardResponse)
@app.post("/api/v1/explain", response_model=StandardResponse)
def explain_impact(req: AnalysisResponseModel):
    data = ExplainData(
        impact=ImpactModel(
            risk_level="HIGH",
            impact_metric=0.18,
            impact_summary="The presence of these implicit demographic proxies reduces the candidate's probability of an interview callback by approximately 18%."
        ),
        explanation=ExplanationModel(
            explanation_text="The algorithmic parser penalized the applicant because their organizational affiliations and graduation dates act as strong implicit markers for age and gender. In the historical hiring dataset, these specific features statistically correlated with rejected profiles, causing the model to incorrectly downgrade a highly qualified candidate.",
            mitigation_steps=[
                "Implement a blind resume parsing layer that automatically redacts university names and graduation dates prior to model grading.",
                "Remove fraternal or sorority affiliations from the feature weighting matrix.",
                "Trigger a manual human-in-the-loop review for this candidate to override the biased algorithmic penalty."
            ]
        )
    )
    return StandardResponse(success=True, data=data, error=None)
