# Strict Integration Rules (Frontend & Backend)

To guarantee a zero-friction hackathon and prevent "undefined is not an object" API bugs, both frontend and backend teams MUST strictly adhere to these rules.

---

### 1. Naming Convention: Strict `camelCase`
*   **Rule:** All JSON payloads transmitted across the network MUST use `camelCase`.
*   **Backend Check:** Python developers use `snake_case` internally but MUST use Pydantic's `alias_generator` (already configured in `models.py`) to auto-serialize everything to `camelCase` before it hits the wire.
*   **Frontend Check:** TypeScript natively expects `camelCase`. Never write mapping logic in your React components to translate keys.

### 2. Null Safety: Required Over Optional
*   **Rule:** To avoid complex nullable logic, treat all core schema fields as **REQUIRED**.
*   **Arrays:** If the backend has no data for a list (e.g., `recommendedActions`), it MUST return `[]` (empty array), **NEVER** `null`.
*   **Strings:** If a string is absent, return `""` (empty string).
*   **Frontend Check:** By guaranteeing arrays exists, the frontend can safely call `.map()` without defensive optional chaining (`?.map()`) which hides broken structure errors.

### 3. API Invocation: The Tunnel Pattern
*   **Rule:** **NEVER write a `fetch()` or `axios` call directly inside a React UI component.**
*   **Frontend Check:** All network requests must pass exclusively through the centralized wrapper in `frontend/src/services/api.ts`.
*   **Why:** This guarantees base routing (`localhost:8000`), headers (`Content-Type: application/json`), and envelope decoding are handled identically across the whole app.

### 4. Error Management: The Standard Envelope
*   **Rule:** HTTP status codes alone are not enough. **Never break the envelope.**
*   **Backend Check:** Instead of crashing and returning a bare `500 Server Error`, catch failures and return `{ "success": false, "data": null, "error": "Human readable error" }` with a `200` or `4xx` status.
*   **Frontend Check:** The UI component simply checks `if (!response.success)`. If true, gracefully display the `response.error` string inside a designated error `<div>` or Toast notification. No try/catch needed in the UI.

### 5. Loading States: Safe Unblocking
*   **Rule:** State synchronization must be strictly deterministic around the API boundaries.
*   **Frontend Check:** Use a dedicated `setIsLoading(boolean)` hook in React.
*   **Execution Order:**
    1. `setIsLoading(true)`
    2. `const res = await api.analyzeResume(...)`
    3. `setIsLoading(false)` (Execute this in a `finally {}` block or strictly sequenced after the await so that a silent failure never leaves the user trapped on a loading spinner).
