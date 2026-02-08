# Quick Start Guide - FNOL Agent

## Step 1: Install Dependencies

First, install the required Python packages:

```bash
pip install -r requirements.txt
```

**Note:** If you only want to test with text files (not PDFs), you can skip this step. The agent will work with text files without PDF libraries.

## Step 2: Prepare Your Document

The agent can process:
- **PDF files** (ACORD forms)
- **Text files** (plain text versions of forms)

You can use the sample documents provided in the `sample_documents/` folder for testing.

## Step 3: Run the Agent

### Option A: Web Interface (Recommended) 🌐

Launch the interactive web application:

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

**Features:**
- 📤 Drag-and-drop file upload
- 📋 Test with sample documents
- 🎨 Beautiful, color-coded results
- 📥 Download JSON results

---

### Option B: Command Line

```bash
python fnol_agent.py <path_to_your_document>
```

**Examples:**
```bash
# Process a PDF file
python fnol_agent.py my_claim.pdf

# Process a text file
python fnol_agent.py sample_documents/sample_fnol_fasttrack.txt
```

---

### Option C: Python Script

Create a Python script:

```python
from fnol_agent import FNOLAgent
import json

# Initialize the agent
agent = FNOLAgent()

# Process your document
result = agent.process_document("path/to/your/document.pdf")

# Print results
print(json.dumps(result, indent=2))
```

### Option D: Run Example Script

```bash
python example_usage.py
```

## Step 4: Understand the Output

The agent returns a JSON object with:

```json
{
  "extractedFields": {
    "policyNumber": "POL-2024-001234",
    "policyholderName": "John Smith",
    "dateOfLoss": "01/15/2024",
    "estimatedDamage": 3500.0,
    ...
  },
  "missingFields": [],
  "recommendedRoute": "fast-track",
  "reasoning": "Estimated damage ($3,500.00) is below $25,000 threshold"
}
```

**Key Fields:**
- `extractedFields`: All extracted information from the document
- `missingFields`: List of required fields that are missing
- `recommendedRoute`: Where the claim should be routed
- `reasoning`: Explanation for the routing decision

## Step 5: Test with Sample Documents

Run the test suite to see the agent in action:

```bash
python test_agent.py
```

This will process all sample documents and show you different routing scenarios.

## Common Routes

- **fast-track**: Damage < $25,000, all fields present
- **manual-review**: Missing mandatory fields
- **investigation**: Fraud indicators detected
- **specialist-queue**: Injury claims
- **standard-processing**: High-value claims ($25,000+)

## Troubleshooting

### "ModuleNotFoundError: No module named 'pdfplumber'"
- Install dependencies: `pip install -r requirements.txt`
- Or use text files instead of PDFs

### "Could not read file as PDF or text"
- Check that the file path is correct
- Ensure the file exists and is readable
- For PDFs, ensure pdfplumber or PyPDF2 is installed

### Fields not being extracted correctly
- The agent uses pattern matching optimized for ACORD forms
- Check that your document follows standard ACORD format
- Some fields may need manual review if format is non-standard

## Next Steps

1. Try processing your own FNOL documents
2. Customize routing rules in `fnol_agent.py` if needed
3. Integrate the agent into your workflow
4. Extend field extraction patterns for your specific forms

## Need Help?

Check the `README.md` for detailed documentation.

