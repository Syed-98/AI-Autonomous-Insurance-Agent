"""
Script to create sample FNOL documents in text format for testing
"""

def create_sample_fnol_1():
    """Sample FNOL - Fast-track case (low damage)"""
    return """
ACORD AUTOMOBILE LOSS NOTICE
DATE (MM/DD/YYYY): 01/15/2024

AGENCY:
NAME: ABC Insurance Agency
PHONE: (555) 123-4567
ADDRESS: 123 Main Street, Anytown, ST 12345

CARRIER:
POLICY NUMBER: POL-2024-001234
NAIC CODE: 12345
LINE OF BUSINESS: Personal Auto

INSURED:
NAME OF INSURED: John Michael Smith
INSURED'S MAILING ADDRESS: 456 Oak Avenue, Springfield, IL 62701
DATE OF BIRTH: 05/20/1985
MARITAL STATUS: M (Married)
PRIMARY PHONE: (555) 987-6543 (CELL)
PRIMARY E-MAIL ADDRESS: john.smith@email.com

LOSS:
DATE OF LOSS AND TIME: 01/15/2024 02:30 PM
LOCATION OF LOSS:
STREET: 789 Elm Street
CITY: Springfield
STATE: IL
ZIP: 62702

POLICE OR FIRE DEPARTMENT CONTACTED: Yes
REPORT NUMBER: SPR-2024-00123

DESCRIPTION OF ACCIDENT:
Vehicle was rear-ended while stopped at a red light. Minor damage to rear bumper and tailgate. 
No injuries reported. Other driver admitted fault. Police report filed.

INSURED VEHICLE:
VEH #: 1
YEAR: 2020
MAKE: Toyota
MODEL: Camry
BODY TYPE: Sedan
V.I.N.: 4T1B11HK5KU123456
PLATE NUMBER: IL-ABC123
STATE: IL

OWNER'S NAME AND ADDRESS: John Michael Smith (Same as insured)

DRIVER'S NAME AND ADDRESS: John Michael Smith (Same as owner)
DRIVER'S LICENSE NUMBER: D123456789
STATE: IL
PURPOSE OF USE: Personal
USED WITH PERMISSION: Y

DESCRIBE DAMAGE:
Rear bumper has visible dent and scratches. Tailgate has minor damage. 
No structural damage observed.

ESTIMATE AMOUNT: $3,500.00
WHERE CAN VEHICLE BE SEEN?: ABC Auto Body Shop, 321 Repair Lane, Springfield, IL
"""

def create_sample_fnol_2():
    """Sample FNOL - Manual review case (missing fields)"""
    return """
ACORD AUTOMOBILE LOSS NOTICE
DATE (MM/DD/YYYY): 02/20/2024

AGENCY:
NAME: XYZ Insurance Services
PHONE: (555) 234-5678

CARRIER:
NAIC CODE: 67890
LINE OF BUSINESS: Commercial Auto

INSURED:
NAME OF INSURED: Jane Doe Corporation
PRIMARY PHONE: (555) 111-2222 (BUS)

LOSS:
DATE OF LOSS AND TIME: 02/19/2024 10:15 AM

DESCRIPTION OF ACCIDENT:
Delivery truck was involved in an accident. Multiple parties involved.

INSURED VEHICLE:
YEAR: 2018
MAKE: Ford
MODEL: F-150
V.I.N.: 1FTFW1E58JFA12345

DESCRIBE DAMAGE:
Significant front-end damage. Airbags deployed.
"""

def create_sample_fnol_3():
    """Sample FNOL - Injury case (specialist queue)"""
    return """
ACORD AUTOMOBILE LOSS NOTICE
DATE (MM/DD/YYYY): 03/10/2024

AGENCY:
NAME: Premium Insurance Group
PHONE: (555) 345-6789
ADDRESS: 789 Business Blvd, Metropolis, NY 10001

CARRIER:
POLICY NUMBER: POL-2024-005678
NAIC CODE: 11111
LINE OF BUSINESS: Personal Auto

INSURED:
NAME OF INSURED: Robert James Wilson
INSURED'S MAILING ADDRESS: 321 Pine Street, Metropolis, NY 10002
DATE OF BIRTH: 08/15/1978
MARITAL STATUS: S (Single)
PRIMARY PHONE: (555) 444-5555 (CELL)
PRIMARY E-MAIL ADDRESS: robert.wilson@email.com

LOSS:
DATE OF LOSS AND TIME: 03/10/2024 05:45 PM
LOCATION OF LOSS:
STREET: 555 Broadway
CITY: Metropolis
STATE: NY
ZIP: 10003

POLICE OR FIRE DEPARTMENT CONTACTED: Yes
REPORT NUMBER: MET-2024-00456

DESCRIPTION OF ACCIDENT:
T-bone collision at intersection. Driver and passenger were injured and transported to hospital 
via ambulance. Driver sustained broken arm and whiplash. Passenger complained of back pain. 
Medical treatment required. Police report available.

INSURED VEHICLE:
VEH #: 1
YEAR: 2022
MAKE: Honda
MODEL: Accord
BODY TYPE: Sedan
V.I.N.: 1HGCV1F30NA123456
PLATE NUMBER: NY-XYZ789
STATE: NY

OWNER'S NAME AND ADDRESS: Robert James Wilson (Same as insured)

DRIVER'S NAME AND ADDRESS: Robert James Wilson (Same as owner)
DRIVER'S LICENSE NUMBER: D987654321
STATE: NY
PURPOSE OF USE: Personal
USED WITH PERMISSION: Y

DESCRIBE DAMAGE:
Severe damage to driver's side. Door panels crushed. Side airbags deployed. 
Vehicle may be total loss.

ESTIMATE AMOUNT: $18,000.00
WHERE CAN VEHICLE BE SEEN?: Metro Auto Repair, 999 Service Road, Metropolis, NY

INJURED:
NAME & ADDRESS: Robert James Wilson, 321 Pine Street, Metropolis, NY 10002
PHONE: (555) 444-5555
AGE: 45
EXTENT OF INJURY: Broken arm, whiplash, contusions

NAME & ADDRESS: Sarah Wilson, 321 Pine Street, Metropolis, NY 10002
PHONE: (555) 444-5556
AGE: 42
EXTENT OF INJURY: Back pain, neck strain
"""

def create_sample_fnol_4():
    """Sample FNOL - High damage case (standard processing)"""
    return """
ACORD AUTOMOBILE LOSS NOTICE
DATE (MM/DD/YYYY): 04/05/2024

AGENCY:
NAME: Global Insurance Partners
PHONE: (555) 456-7890
ADDRESS: 100 Corporate Drive, Business City, CA 90210

CARRIER:
POLICY NUMBER: POL-2024-009876
NAIC CODE: 22222
LINE OF BUSINESS: Personal Auto

INSURED:
NAME OF INSURED: Maria Elena Rodriguez
INSURED'S MAILING ADDRESS: 654 Maple Drive, Business City, CA 90211
DATE OF BIRTH: 12/03/1990
MARITAL STATUS: M (Married)
PRIMARY PHONE: (555) 777-8888 (CELL)
PRIMARY E-MAIL ADDRESS: maria.rodriguez@email.com

LOSS:
DATE OF LOSS AND TIME: 04/05/2024 08:20 AM
LOCATION OF LOSS:
STREET: 200 Highway 101
CITY: Business City
STATE: CA
ZIP: 90212

POLICE OR FIRE DEPARTMENT CONTACTED: Yes
REPORT NUMBER: BC-2024-00789

DESCRIPTION OF ACCIDENT:
Multi-vehicle collision on highway during rush hour. Vehicle was struck from behind and pushed 
into vehicle in front. Chain reaction accident involving 4 vehicles total. Weather conditions 
were clear. Road conditions were dry.

INSURED VEHICLE:
VEH #: 1
YEAR: 2021
MAKE: BMW
MODEL: X5
BODY TYPE: SUV
V.I.N.: 5UXCR6C05M9A12345
PLATE NUMBER: CA-7ABC89
STATE: CA

OWNER'S NAME AND ADDRESS: Maria Elena Rodriguez (Same as insured)

DRIVER'S NAME AND ADDRESS: Maria Elena Rodriguez (Same as owner)
DRIVER'S LICENSE NUMBER: D555666777
STATE: CA
PURPOSE OF USE: Personal
USED WITH PERMISSION: Y

DESCRIBE DAMAGE:
Extensive front and rear damage. Both bumpers destroyed. Hood and trunk damaged. 
Radiator and engine components may be affected. Frame damage suspected.

ESTIMATE AMOUNT: $42,500.00
WHERE CAN VEHICLE BE SEEN?: Elite Auto Body, 500 Repair Avenue, Business City, CA 90213

OTHER VEHICLE / PROPERTY DAMAGED:
VEH #: 1
YEAR: 2019
MAKE: Chevrolet
MODEL: Silverado
V.I.N.: 1GCVKREC5KZ123456
PLATE NUMBER: CA-8DEF90
"""

def create_sample_fnol_5():
    """Sample FNOL - Fraud indicator case"""
    return """
ACORD AUTOMOBILE LOSS NOTICE
DATE (MM/DD/YYYY): 05/12/2024

AGENCY:
NAME: Trust Insurance Agency
PHONE: (555) 567-8901

CARRIER:
POLICY NUMBER: POL-2024-012345
NAIC CODE: 33333

INSURED:
NAME OF INSURED: David Lee Thompson
PRIMARY PHONE: (555) 999-0000

LOSS:
DATE OF LOSS AND TIME: 05/11/2024 11:30 PM
LOCATION OF LOSS: 123 Desert Road, Remote Area, AZ 85001

DESCRIPTION OF ACCIDENT:
The description provided seems inconsistent with the reported damage. The timeline of events 
does not match witness statements. Some details appear staged or fabricated. Multiple 
discrepancies noted in the claim information.

INSURED VEHICLE:
YEAR: 2015
MAKE: Nissan
MODEL: Altima
V.I.N.: 1N4AL3AP5FC123456

DESCRIBE DAMAGE:
Damage appears inconsistent with reported accident. Paint transfer patterns suggest 
different scenario than described.

ESTIMATE AMOUNT: $15,000.00
"""

if __name__ == "__main__":
    import os
    
    # Create samples directory
    os.makedirs("sample_documents", exist_ok=True)
    
    # Create sample documents
    samples = [
        ("sample_fnol_fasttrack.txt", create_sample_fnol_1),
        ("sample_fnol_missing_fields.txt", create_sample_fnol_2),
        ("sample_fnol_injury.txt", create_sample_fnol_3),
        ("sample_fnol_high_damage.txt", create_sample_fnol_4),
        ("sample_fnol_fraud.txt", create_sample_fnol_5),
    ]
    
    for filename, content_func in samples:
        filepath = os.path.join("sample_documents", filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content_func())
        print(f"Created: {filepath}")

