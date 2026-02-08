"""
Example usage of the FNOL Agent
"""

from fnol_agent import FNOLAgent
import json

# Initialize the agent
agent = FNOLAgent()

# Process a document
result = agent.process_document("sample_documents/sample_fnol_fasttrack.txt")

# Display results
print("=" * 80)
print("FNOL Processing Results")
print("=" * 80)
print()

print("Extracted Fields:")
print("-" * 80)
for key, value in result["extractedFields"].items():
    if value:
        if isinstance(value, float):
            print(f"  {key}: ${value:,.2f}")
        elif isinstance(value, dict):
            print(f"  {key}: {json.dumps(value)}")
        elif isinstance(value, list):
            print(f"  {key}: {', '.join(str(v) for v in value)}")
        else:
            print(f"  {key}: {value}")

print()
print("Missing Fields:")
print("-" * 80)
if result["missingFields"]:
    for field in result["missingFields"]:
        print(f"  - {field}")
else:
    print("  None")

print()
print("Routing Decision:")
print("-" * 80)
print(f"  Route: {result['recommendedRoute']}")
print(f"  Reasoning: {result['reasoning']}")

print()
print("Full JSON Output:")
print("-" * 80)
print(json.dumps(result, indent=2, ensure_ascii=False))

