# AI Coding Work Samples

## Project: Sales Data Q&A Chatbot

### 1. AI-Assisted Debugging: Environment Variable Loading

**Problem:**

The application initially failed to load the Groq API key from the `.env` file.

**Investigation:**

The environment file was not being loaded from the intended project directory.

**Solution:**

Used Python's `pathlib` to construct the environment file path relative to the application.

```python
BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")
```

**Result:**

The API key was successfully loaded.

### 2. AI-Assisted Debugging: Groq Model Configuration

**Problem:**

The Groq API returned a 404 error because the previously configured model was unavailable.

**Solution:**

Updated the model configuration to:

```env
GROQ_MODEL=openai/gpt-oss-120b
```

**Result:**

The API connection worked and the chatbot successfully generated responses.

### 3. AI-Assisted Development: Query Planning

**Objective:**

Allow users to ask questions about sales data using natural language.

**Implementation:**

- Used Groq to convert natural-language questions into structured JSON query plans.
- Added validation for metrics, columns, filters and sorting.
- Used Pandas to execute calculations.
- Prevented the AI model from independently calculating numerical answers.

### 4. AI-Assisted Development: Data Validation

**Objective:**

Prevent invalid CSV data from breaking the application.

**Implementation:**

- Checked required columns.
- Validated date formats.
- Converted numerical columns using Pandas.
- Rejected negative units and prices.
- Calculated revenue using `units * unit_price`.

### 5. Testing and Verification

The application was tested locally, and the deployed Streamlit application was opened successfully. The live AI response was not independently confirmed during the review.

Verified functionality:

- Groq API connection.
- Sales data processing.
- Natural-language query handling.
- Numerical calculations using Pandas.
- AI-generated explanations.
- Query result display.
- Suggested follow-up questions.

**Note:** This document summarizes the actual AI-assisted development and debugging work. It is not a verbatim transcript of the original AI conversations.
