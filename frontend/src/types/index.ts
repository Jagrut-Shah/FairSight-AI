// Shared Data Models adhering to the API contract

export interface StandardResponse<T> {
  success: boolean;
  data: T | null;
  error: string | null;
}

// 1. Resume Input Model
export interface ResumeInputModel {
  candidateId: string;
  resumeText: string;
  jobRole: string;
}

// 2. Analysis Response Model
export interface AnalysisResponseModel {
  fairnessScore: number;
  biasDetected: boolean;
  flaggedKeywords: string[];
}

// 3. Impact Model
export interface ImpactModel {
  riskLevel: string;
  impactMetric: number;
  impactSummary: string;
}

// 4. Explanation Model
export interface ExplanationModel {
  explanationText: string;
  mitigationSteps: string[];
}

// Endpoint aggregate responses using the models
export interface AnalyzeData {
  analysis: AnalysisResponseModel;
}

export interface ExplainData {
  impact: ImpactModel;
  explanation: ExplanationModel;
}
