# FairSight AI - Data Models

This document provides the definitive structure for the 4 core data models representing the Resume Analysis flow.

---

### 1. Resume Input Model
**Purpose**: Sent by the frontend containing the candidate's core profile and target role. The `/analyze` endpoint consumes this.
*   `candidateId` (string): Unique identifier for the applicant.
*   `resumeText` (string): Raw or parsed textual content of the resume.
*   `jobRole` (string): The title/role the candidate is applying for.

### 2. Analysis Response Model
**Purpose**: Returned by the `/analyze` endpoint (and sent to `/explain`). Contains the direct mathematical bias detection flags.
*   `fairnessScore` (number): A continuous score (e.g., 0-100) indicating the objectivity of the resume parsing.
*   `biasDetected` (boolean): Flag indicating whether potential bias variables influenced the score negatively.
*   `flaggedKeywords` (array of strings): Specific proxies found in the text (e.g., `["college sorority", "graduation year 1995"]`).

### 3. Impact Model
**Purpose**: Represents how the detected bias quantitatively alters real-world hiring outcome probabilities.
*   `riskLevel` (string): Classification bracket ("LOW", "MEDIUM", "HIGH").
*   `impactMetric` (number): E.g., The percentage drop in interview probability.
*   `impactSummary` (string): A short statistical summary.

### 4. Explanation Model
**Purpose**: The Gemini-generated qualitative analysis detailing the bias mechanics and providing actionable remedies.
*   `explanationText` (string): Narrative overview of why the keywords flagged as bias.
*   `mitigationSteps` (array of strings): Recommended actions for the recruiter to eliminate the bias.
