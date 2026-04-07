from pydantic import BaseModel, ConfigDict
from typing import List, Optional, Any

def to_camel(string: str) -> str:
    parts = string.split('_')
    return parts[0] + ''.join(word.capitalize() for word in parts[1:])

class CamelCaseModel(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        from_attributes=True
    )

class StandardResponse(CamelCaseModel):
    success: bool
    data: Optional[Any] = None
    error: Optional[str] = None

# 1. Resume Input Model
class ResumeInputModel(CamelCaseModel):
    candidate_id: str
    resume_text: str
    job_role: str

# 2. Analysis Response Model
class AnalysisResponseModel(CamelCaseModel):
    fairness_score: float
    bias_detected: bool
    flagged_keywords: List[str]

# 3. Impact Model
class ImpactModel(CamelCaseModel):
    risk_level: str
    impact_metric: float
    impact_summary: str

# 4. Explanation Model
class ExplanationModel(CamelCaseModel):
    explanation_text: str
    mitigation_steps: List[str]

# Endpoint Aggregate Models
class AnalyzeData(CamelCaseModel):
    analysis: AnalysisResponseModel

class ExplainData(CamelCaseModel):
    impact: ImpactModel
    explanation: ExplanationModel
