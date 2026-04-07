import { 
  StandardResponse, 
  ResumeInputModel, 
  AnalyzeData, 
  AnalysisResponseModel, 
  ExplainData 
} from '../types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

async function fetchWrapper<T>(endpoint: string, options: RequestInit): Promise<StandardResponse<T>> {
  try {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
    });

    if (!response.ok) {
      throw new Error(`HTTP Error: ${response.status}`);
    }

    const json: StandardResponse<T> = await response.json();
    return json;
  } catch (err: unknown) {
    const errorMessage = err instanceof Error ? err.message : "Unknown API error occurred";
    return {
      success: false,
      data: null,
      error: errorMessage
    };
  }
}

export const analyzeResume = (payload: ResumeInputModel) => {
  return fetchWrapper<AnalyzeData>('/api/v1/analyze', {
    method: 'POST',
    body: JSON.stringify(payload),
  });
};

export const explainImpact = (payload: AnalysisResponseModel) => {
  return fetchWrapper<ExplainData>('/api/v1/explain', {
    method: 'POST',
    body: JSON.stringify(payload),
  });
};
