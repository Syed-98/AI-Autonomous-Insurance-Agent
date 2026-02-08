"""
FNOL (First Notice of Loss) Processing Agent
Extracts fields from ACORD forms and routes claims to appropriate workflows.
"""

import re
import json
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict

# Optional PDF parsing libraries
try:
    import pdfplumber
    PDFPLUMBER_AVAILABLE = True
except ImportError:
    PDFPLUMBER_AVAILABLE = False

try:
    import PyPDF2
    PYPDF2_AVAILABLE = True
except ImportError:
    PYPDF2_AVAILABLE = False


@dataclass
class FNOLResult:
    """Structure for FNOL processing results"""
    extractedFields: Dict[str, Any]
    missingFields: List[str]
    recommendedRoute: str
    reasoning: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "extractedFields": self.extractedFields,
            "missingFields": self.missingFields,
            "recommendedRoute": self.recommendedRoute,
            "reasoning": self.reasoning
        }


class FNOLAgent:
    """Main agent for processing FNOL documents"""
    
    # Mandatory fields that must be present
    MANDATORY_FIELDS = [
        "policyNumber",
        "policyholderName",
        "dateOfLoss",
        "locationOfLoss",
        "description",
        "claimType"
    ]
    
    # Fraud-related keywords
    FRAUD_KEYWORDS = [
        "fraud", "fraudulent", "inconsistent", "staged", "suspicious",
        "false claim", "misleading", "deceptive", "conspiracy"
    ]
    
    # Injury-related keywords
    INJURY_KEYWORDS = [
        "injury", "injured", "hospital", "medical", "ambulance",
        "pain", "fracture", "broken", "wound", "bleeding"
    ]
    
    def __init__(self):
        self.extracted_fields = {}
        self.missing_fields = []
    
    def process_document(self, document_path: str) -> Dict[str, Any]:
        """
        Main entry point for processing a FNOL document
        
        Args:
            document_path: Path to the PDF or text document
            
        Returns:
            Dictionary with extractedFields, missingFields, recommendedRoute, and reasoning
        """
        # Extract text from PDF or text file
        text = self._extract_text_from_pdf(document_path)
        
        # Extract fields
        self.extracted_fields = self._extract_fields(text)
        
        # Identify missing fields
        self.missing_fields = self._identify_missing_fields()
        
        # Determine routing
        route, reasoning = self._determine_route()
        
        # Create result
        result = FNOLResult(
            extractedFields=self.extracted_fields,
            missingFields=self.missing_fields,
            recommendedRoute=route,
            reasoning=reasoning
        )
        
        return result.to_dict()
    
    def _extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text content from PDF or text file"""
        import os
        
        # Check file extension
        file_ext = os.path.splitext(pdf_path)[1].lower()
        
        # If it's a text file, read directly
        if file_ext in ['.txt', '.text']:
            try:
                with open(pdf_path, 'r', encoding='utf-8') as f:
                    return f.read()
            except Exception as e:
                raise Exception(f"Could not read text file: {e}")
        
        # For PDF files, try PDF parsing
        text = ""
        
        # Try pdfplumber first
        if PDFPLUMBER_AVAILABLE:
            try:
                with pdfplumber.open(pdf_path) as pdf:
                    for page in pdf.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
                if text.strip():
                    return text
            except Exception:
                # Silently continue to next method
                pass
        
        # Fallback to PyPDF2
        if PYPDF2_AVAILABLE:
            try:
                with open(pdf_path, 'rb') as file:
                    pdf_reader = PyPDF2.PdfReader(file)
                    for page in pdf_reader.pages:
                        text += page.extract_text() + "\n"
                if text.strip():
                    return text
            except Exception:
                # Silently continue to next method
                pass
        
        # If PDF parsing fails, try reading as text file (for files without extension)
        try:
            with open(pdf_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            raise Exception(f"Could not read file as PDF or text: {e}")
    
    def _extract_fields(self, text: str) -> Dict[str, Any]:
        """Extract all relevant fields from the document text"""
        fields = {}
        
        # Policy Information
        fields["policyNumber"] = self._extract_policy_number(text)
        fields["policyholderName"] = self._extract_policyholder_name(text)
        fields["effectiveDates"] = self._extract_effective_dates(text)
        
        # Incident Information
        fields["dateOfLoss"] = self._extract_date_of_loss(text)
        fields["timeOfLoss"] = self._extract_time_of_loss(text)
        fields["locationOfLoss"] = self._extract_location(text)
        fields["description"] = self._extract_description(text)
        
        # Involved Parties
        fields["claimant"] = self._extract_claimant(text)
        fields["thirdParties"] = self._extract_third_parties(text)
        fields["contactDetails"] = self._extract_contact_details(text)
        
        # Asset Details
        fields["assetType"] = self._extract_asset_type(text)
        fields["assetId"] = self._extract_asset_id(text)
        fields["estimatedDamage"] = self._extract_estimated_damage(text)
        
        # Other Fields
        fields["claimType"] = self._extract_claim_type(text)
        fields["attachments"] = self._extract_attachments(text)
        fields["initialEstimate"] = self._extract_initial_estimate(text)
        
        # Additional ACORD-specific fields
        fields["vin"] = self._extract_vin(text)
        fields["vehicleYear"] = self._extract_vehicle_year(text)
        fields["vehicleMake"] = self._extract_vehicle_make(text)
        fields["vehicleModel"] = self._extract_vehicle_model(text)
        fields["plateNumber"] = self._extract_plate_number(text)
        
        return fields
    
    def _extract_policy_number(self, text: str) -> Optional[str]:
        """Extract policy number"""
        patterns = [
            r"POLICY\s+NUMBER[:\s]+([A-Z0-9\-]+)",
            r"Policy\s+Number[:\s]+([A-Z0-9\-]+)",
            r"POLICY\s+#[:\s]+([A-Z0-9\-]+)",
            r"Policy\s+#[:\s]+([A-Z0-9\-]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None
    
    def _extract_policyholder_name(self, text: str) -> Optional[str]:
        """Extract policyholder/insured name"""
        patterns = [
            r"NAME\s+OF\s+INSURED[:\s]+([A-Z\s,]+?)(?:\n|INSURED|DATE|PRIMARY|MARITAL|$)",
            r"Insured['\s]s?\s+Name[:\s]+([A-Z\s,]+?)(?:\n|INSURED|DATE|PRIMARY|MARITAL|$)",
            r"POLICYHOLDER[:\s]+([A-Z\s,]+?)(?:\n|INSURED|DATE|PRIMARY|MARITAL|$)",
            r"Policyholder[:\s]+([A-Z\s,]+?)(?:\n|INSURED|DATE|PRIMARY|MARITAL|$)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
            if match:
                name = match.group(1).strip()
                # Remove common suffixes that might be captured
                name = re.sub(r'\s+(INSURED|PRIMARY|PHONE|DATE|MARITAL).*$', '', name, flags=re.IGNORECASE)
                # Clean up name (take first 50 chars, remove extra spaces)
                name = re.sub(r'\s+', ' ', name)[:50]
                return name if name else None
        return None
    
    def _extract_effective_dates(self, text: str) -> Optional[str]:
        """Extract policy effective dates"""
        patterns = [
            r"EFFECTIVE\s+DATE[:\s]+(\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4})",
            r"Effective\s+Date[:\s]+(\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4})",
            r"Policy\s+Period[:\s]+(\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4})",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None
    
    def _extract_date_of_loss(self, text: str) -> Optional[str]:
        """Extract date of loss"""
        patterns = [
            r"DATE\s+OF\s+LOSS\s+AND\s+TIME[:\s]+(\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4})",
            r"DATE\s+OF\s+LOSS[:\s]+(\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4})",
            r"Date\s+of\s+Loss[:\s]+(\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4})",
            r"Loss\s+Date[:\s]+(\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4})",
            r"Incident\s+Date[:\s]+(\d{1,2}[/\-]\d{1,2}[/\-]\d{2,4})",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None
    
    def _extract_time_of_loss(self, text: str) -> Optional[str]:
        """Extract time of loss"""
        patterns = [
            r"TIME[:\s]+(\d{1,2}:\d{2}\s*(?:AM|PM|am|pm))",
            r"Time\s+of\s+Loss[:\s]+(\d{1,2}:\d{2}\s*(?:AM|PM|am|pm))",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        return None
    
    def _extract_location(self, text: str) -> Optional[str]:
        """Extract location of loss"""
        patterns = [
            r"LOCATION\s+OF\s+LOSS[:\s]+([^\n]+)",
            r"Location[:\s]+([^\n]+)",
            r"STREET[:\s]+([^\n]+)",
            r"Address[:\s]+([^\n]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
            if match:
                location = match.group(1).strip()
                # Clean up location
                location = re.sub(r'\s+', ' ', location)[:100]
                return location if location else None
        return None
    
    def _extract_description(self, text: str) -> Optional[str]:
        """Extract accident/incident description"""
        patterns = [
            r"DESCRIPTION\s+OF\s+ACCIDENT[:\s]+([^\n]+(?:\n[^\n]+){0,5})",
            r"Description[:\s]+([^\n]+(?:\n[^\n]+){0,5})",
            r"REMARKS[:\s]+([^\n]+(?:\n[^\n]+){0,5})",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE | re.DOTALL)
            if match:
                desc = match.group(1).strip()
                # Clean up description
                desc = re.sub(r'\s+', ' ', desc)[:500]
                return desc if desc else None
        return None
    
    def _extract_claimant(self, text: str) -> Optional[str]:
        """Extract claimant information"""
        patterns = [
            r"CLAIMANT[:\s]+([A-Z\s,]+)",
            r"Claimant[:\s]+([A-Z\s,]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()[:100]
        return None
    
    def _extract_third_parties(self, text: str) -> List[str]:
        """Extract third party information"""
        parties = []
        patterns = [
            r"OTHER\s+VEHICLE[:\s]+([^\n]+)",
            r"Third\s+Party[:\s]+([^\n]+)",
        ]
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            parties.extend([m.strip()[:100] for m in matches if m.strip()])
        return parties if parties else []
    
    def _extract_contact_details(self, text: str) -> Dict[str, Optional[str]]:
        """Extract contact details"""
        contact = {}
        
        # Phone
        phone_patterns = [
            r"PHONE[:\s]+([\d\-\(\)\s]+)",
            r"Phone[:\s]+([\d\-\(\)\s]+)",
            r"(\d{3}[-\.\s]?\d{3}[-\.\s]?\d{4})",
        ]
        for pattern in phone_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                contact["phone"] = re.sub(r'[^\d]', '', match.group(1))[:15]
                break
        
        # Email
        email_pattern = r"([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})"
        email_match = re.search(email_pattern, text)
        if email_match:
            contact["email"] = email_match.group(1)
        
        return contact
    
    def _extract_asset_type(self, text: str) -> Optional[str]:
        """Extract asset type (vehicle, property, etc.)"""
        if re.search(r"VEHICLE|AUTOMOBILE|AUTO|CAR", text, re.IGNORECASE):
            return "Vehicle"
        elif re.search(r"PROPERTY|HOME|HOUSE|BUILDING", text, re.IGNORECASE):
            return "Property"
        elif re.search(r"PERSONAL\s+PROPERTY", text, re.IGNORECASE):
            return "Personal Property"
        return None
    
    def _extract_asset_id(self, text: str) -> Optional[str]:
        """Extract asset ID (VIN, property ID, etc.)"""
        vin = self._extract_vin(text)
        if vin:
            return vin
        return None
    
    def _extract_vin(self, text: str) -> Optional[str]:
        """Extract Vehicle Identification Number"""
        patterns = [
            r"V\.I\.N\.?[:\s]+([A-Z0-9]{17})",
            r"VIN[:\s]+([A-Z0-9]{17})",
            r"([A-HJ-NPR-Z0-9]{17})",  # Standard VIN format
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                vin = match.group(1).strip().upper()
                if len(vin) == 17:
                    return vin
        return None
    
    def _extract_vehicle_year(self, text: str) -> Optional[str]:
        """Extract vehicle year"""
        patterns = [
            r"YEAR[:\s]+(\d{4})",
            r"Vehicle\s+Year[:\s]+(\d{4})",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                year = match.group(1)
                if 1900 <= int(year) <= 2100:
                    return year
        return None
    
    def _extract_vehicle_make(self, text: str) -> Optional[str]:
        """Extract vehicle make"""
        patterns = [
            r"MAKE[:\s]+([A-Z\s]+?)(?:\n|MODEL|BODY|V\.I\.N\.|VIN|$)",
            r"Vehicle\s+Make[:\s]+([A-Z\s]+?)(?:\n|MODEL|BODY|V\.I\.N\.|VIN|$)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                make = match.group(1).strip()
                # Remove common suffixes
                make = re.sub(r'\s+(MODEL|BODY|V\.I\.N\.|VIN).*$', '', make, flags=re.IGNORECASE)
                make = make[:30]
                return make if make else None
        return None
    
    def _extract_vehicle_model(self, text: str) -> Optional[str]:
        """Extract vehicle model"""
        patterns = [
            r"MODEL[:\s]+([A-Z0-9\s]+?)(?:\n|BODY|V\.I\.N\.|VIN|PLATE|$)",
            r"Vehicle\s+Model[:\s]+([A-Z0-9\s]+?)(?:\n|BODY|V\.I\.N\.|VIN|PLATE|$)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                model = match.group(1).strip()
                # Remove common suffixes
                model = re.sub(r'\s+(BODY|V\.I\.N\.|VIN|PLATE).*$', '', model, flags=re.IGNORECASE)
                model = model[:30]
                return model if model else None
        return None
    
    def _extract_plate_number(self, text: str) -> Optional[str]:
        """Extract license plate number"""
        patterns = [
            r"PLATE\s+NUMBER[:\s]+([A-Z0-9\-]+)",
            r"License\s+Plate[:\s]+([A-Z0-9\-]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()[:15]
        return None
    
    def _extract_estimated_damage(self, text: str) -> Optional[float]:
        """Extract estimated damage amount"""
        patterns = [
            r"ESTIMATE\s+AMOUNT[:\s]+\$?([\d,]+\.?\d*)",
            r"Estimated\s+Damage[:\s]+\$?([\d,]+\.?\d*)",
            r"Damage\s+Estimate[:\s]+\$?([\d,]+\.?\d*)",
            r"\$([\d,]+\.?\d*)",  # Any dollar amount
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                try:
                    amount_str = match.group(1).replace(',', '')
                    amount = float(amount_str)
                    if 0 <= amount <= 1000000:  # Reasonable range
                        return amount
                except ValueError:
                    continue
        return None
    
    def _extract_claim_type(self, text: str) -> Optional[str]:
        """Extract claim type"""
        text_lower = text.lower()
        
        if any(keyword in text_lower for keyword in self.INJURY_KEYWORDS):
            return "Injury"
        elif re.search(r"theft|stolen", text_lower):
            return "Theft"
        elif re.search(r"collision|accident|crash", text_lower):
            return "Collision"
        elif re.search(r"comprehensive|vandalism|fire|flood", text_lower):
            return "Comprehensive"
        elif re.search(r"liability|property\s+damage", text_lower):
            return "Liability"
        return None
    
    def _extract_attachments(self, text: str) -> List[str]:
        """Extract attachment information"""
        attachments = []
        if re.search(r"photos?|images?|pictures?", text, re.IGNORECASE):
            attachments.append("Photos")
        if re.search(r"police\s+report|incident\s+report", text, re.IGNORECASE):
            attachments.append("Police Report")
        if re.search(r"medical\s+records?|hospital\s+records?", text, re.IGNORECASE):
            attachments.append("Medical Records")
        return attachments
    
    def _extract_initial_estimate(self, text: str) -> Optional[float]:
        """Extract initial estimate amount"""
        return self._extract_estimated_damage(text)
    
    def _identify_missing_fields(self) -> List[str]:
        """Identify missing mandatory fields"""
        missing = []
        for field in self.MANDATORY_FIELDS:
            value = self.extracted_fields.get(field)
            if not value or (isinstance(value, str) and not value.strip()):
                missing.append(field)
        return missing
    
    def _determine_route(self) -> tuple[str, str]:
        """
        Determine routing based on extracted fields and rules
        
        Returns:
            Tuple of (route, reasoning)
        """
        reasoning_parts = []
        
        # Check for fraud indicators
        description = self.extracted_fields.get("description", "").lower()
        if any(keyword in description for keyword in self.FRAUD_KEYWORDS):
            return ("investigation", "Fraud-related keywords detected in description")
        
        # Check for injury claims
        claim_type = self.extracted_fields.get("claimType", "").lower()
        if claim_type == "injury" or any(keyword in description for keyword in self.INJURY_KEYWORDS):
            return ("specialist-queue", "Injury claim detected - requires specialist handling")
        
        # Check for missing mandatory fields
        if self.missing_fields:
            missing_str = ", ".join(self.missing_fields)
            return ("manual-review", f"Missing mandatory fields: {missing_str}")
        
        # Check estimated damage for fast-track
        estimated_damage = self.extracted_fields.get("estimatedDamage")
        if estimated_damage is not None:
            if estimated_damage < 25000:
                return ("fast-track", f"Estimated damage (${estimated_damage:,.2f}) is below $25,000 threshold")
            else:
                reasoning_parts.append(f"Estimated damage (${estimated_damage:,.2f}) exceeds fast-track threshold")
        
        # Default to manual review if damage estimate is missing
        if estimated_damage is None:
            return ("manual-review", "Estimated damage not provided - requires manual assessment")
        
        # If all checks pass but damage is high, route to standard processing
        return ("standard-processing", "Claim meets all requirements for standard processing")


def main():
    """Main entry point for command-line usage"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python fnol_agent.py <path_to_pdf_or_txt_file>")
        sys.exit(1)
    
    document_path = sys.argv[1]
    
    agent = FNOLAgent()
    result = agent.process_document(document_path)
    
    # Pretty print JSON output
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

