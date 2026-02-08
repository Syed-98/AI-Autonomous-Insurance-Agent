"""
Test script for FNOL Agent
Tests the agent with sample documents
"""

import json
import os
from fnol_agent import FNOLAgent


def test_with_text_file(text_file_path: str):
    """Test agent with a text file (simulating PDF content)"""
    agent = FNOLAgent()
    
    # Read text file
    with open(text_file_path, "r", encoding="utf-8") as f:
        text = f.read()
    
    # Extract fields
    agent.extracted_fields = agent._extract_fields(text)
    agent.missing_fields = agent._identify_missing_fields()
    
    # Determine route
    route, reasoning = agent._determine_route()
    
    # Create result
    result = {
        "extractedFields": agent.extracted_fields,
        "missingFields": agent.missing_fields,
        "recommendedRoute": route,
        "reasoning": reasoning
    }
    
    return result


def main():
    """Run tests on sample documents"""
    print("=" * 80)
    print("FNOL Agent Test Suite")
    print("=" * 80)
    print()
    
    sample_dir = "sample_documents"
    
    if not os.path.exists(sample_dir):
        print(f"Sample documents directory not found. Creating sample documents...")
        import create_sample_documents
        create_sample_documents.main()
        print()
    
    # Get all sample files
    sample_files = [
        f for f in os.listdir(sample_dir) 
        if f.endswith(".txt") and f.startswith("sample_fnol")
    ]
    
    if not sample_files:
        print("No sample files found!")
        return
    
    # Test each sample
    for filename in sorted(sample_files):
        filepath = os.path.join(sample_dir, filename)
        print(f"\n{'=' * 80}")
        print(f"Testing: {filename}")
        print(f"{'=' * 80}")
        
        try:
            result = test_with_text_file(filepath)
            
            # Print results
            print("\nEXTRACTED FIELDS:")
            print("-" * 80)
            for key, value in result["extractedFields"].items():
                if value:  # Only show non-empty fields
                    if isinstance(value, float):
                        print(f"  {key}: ${value:,.2f}")
                    elif isinstance(value, list):
                        print(f"  {key}: {', '.join(str(v) for v in value) if value else 'None'}")
                    else:
                        print(f"  {key}: {value}")
            
            print("\nMISSING FIELDS:")
            print("-" * 80)
            if result["missingFields"]:
                for field in result["missingFields"]:
                    print(f"  - {field}")
            else:
                print("  None")
            
            print("\nROUTING DECISION:")
            print("-" * 80)
            print(f"  Route: {result['recommendedRoute']}")
            print(f"  Reasoning: {result['reasoning']}")
            
            # Print JSON output
            print("\nJSON OUTPUT:")
            print("-" * 80)
            print(json.dumps(result, indent=2, ensure_ascii=False))
            
        except Exception as e:
            print(f"\nERROR: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "=" * 80)
    print("Test Suite Complete")
    print("=" * 80)


if __name__ == "__main__":
    main()

