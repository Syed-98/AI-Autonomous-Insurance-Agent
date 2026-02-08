# Autonomous Insurance Agent - FNOL Processing System

A lightweight agent that extracts key fields from First Notice of Loss (FNOL) documents, validates them, and routes claims to appropriate workflows.

## Features

- **Field Extraction**: Extracts policy information, incident details, involved parties, and asset information from ACORD forms
- **Validation**: Identifies missing or inconsistent fields
- **Intelligent Routing**: Classifies claims and routes to:
  - Fast-track (damage < $25,000)
  - Manual review (missing mandatory fields)
  - Investigation (fraud indicators)
  - Specialist queue (injury claims)
- **JSON Output**: Structured output with extracted fields, missing fields, routing recommendation, and reasoning

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Web Interface (Recommended)

```bash
streamlit run app.py
```

Open your browser to `http://localhost:8501` for an interactive interface with:
- Drag-and-drop file upload
- Sample document testing
- Beautiful result visualization
- JSON export

### Command Line

```bash
python fnol_agent.py <path_to_pdf_file>
```

Or use the Python API:

```python
from fnol_agent import FNOLAgent

agent = FNOLAgent()
result = agent.process_document("sample_fnol.pdf")
print(result)
```

## Output Format

```json
{
  "extractedFields": {
    "policyNumber": "...",
    "policyholderName": "...",
    "dateOfLoss": "...",
    "estimatedDamage": 15000,
    ...
  },
  "missingFields": ["field1", "field2"],
  "recommendedRoute": "fast-track",
  "reasoning": "Estimated damage is below $25,000 threshold"
}
```

## Routing Rules

- **Fast-track**: Estimated damage < $25,000
- **Manual Review**: Any mandatory field is missing
- **Investigation Flag**: Description contains fraud-related keywords
- **Specialist Queue**: Claim type = injury

---

## Author

**Made by Syed Aman Rukhsar**

