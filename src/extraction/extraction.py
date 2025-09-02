import re
from typing import Dict, Optional

def extract_address_components(text: str) -> dict | None:
    """
    Extracts address components from the given text block.
    
    Args:
        text (str): The text containing the address information.
    
    Returns:
        dict | None: A dictionary with address components or None if not found.
    """
    location_match = re.search(r'Location: (.*)', text)
    if not location_match:
        return None
    
    address = location_match.group(1).strip()
    
    # Regex pattern for US address format: number street, city, state zip, country
    pattern = r'(\d+) ([\w\s]+), ([\w\s]+), (\w+) (\d+), ([\w\s]+)'
    match = re.match(pattern, address)
    if match:
        return {
            'street_number': match.group(1),
            'street_name': match.group(2),
            'city': match.group(3),
            'state': match.group(4),
            'zip_code': match.group(5),
            'country': match.group(6)
        }
    return None

def extract_property_details(text: str) -> dict:
    """
    Extracts all key property details from the given text block, including address components.
    
    Args:
        text (str): The text containing the property details.
    
    Returns:
        dict: A dictionary with all extracted fields.
    """
    details = {}
    
    # Extract property_id
    id_match = re.search(r'PROPERTY DETAILS - ID: ([\w-]+)', text)
    if id_match:
        details['property_id'] = id_match.group(1)
    
    # Extract contact
    contact_match = re.search(r'Contact: ([\w\s]+) \(([\w]+)\) \| ([\w.@]+)', text)
    if contact_match:
        details['contact_name'] = contact_match.group(1).strip()
        details['contact_type'] = contact_match.group(2)
        details['contact_email'] = contact_match.group(3)
    
    # Extract additional details
    add_match = re.search(r'Additional Details: Built (\d+) \| Sq Ft: ([\d,]+) \| Lot: ([\d.]+ acres)', text)
    if add_match:
        details['year_built'] = add_match.group(1)
        details['square_footage'] = add_match.group(2)
        details['lot_size'] = add_match.group(3)
    
    # Extract date_extracted (from Last Updated)
    date_match = re.search(r'Last Updated: ([\w\s,]+) by', text)
    if date_match:
        details['date_extracted'] = date_match.group(1).strip()
    
    # Extract address components
    address = extract_address_components(text)
    if address:
        details.update(address)
    
    return details

def validate_property_details(details: Dict[str, str]) -> bool:
    """
    Validates the extracted property details.
    
    Args:
        details (Dict[str, str]): The extracted property details.
    
    Returns:
        bool: True if all present fields are valid, False otherwise.
    """
    # Define validation patterns
    email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    zip_pattern = r'^\d{5}$'
    state_pattern = r'^[A-Z]{2}$'
    year_pattern = r'^\d{4}$'
    number_pattern = r'^\d+(,\d{3})*(\.\d+)?$'
    
    # Required fields check
    required_fields = ['property_id', 'street_number', 'street_name', 'city', 'state', 'zip_code', 'country']
    for field in required_fields:
        if field not in details or not details[field]:
            return False
    
    # Validate email if present
    if 'contact_email' in details and not re.match(email_pattern, details['contact_email']):
        return False
    
    # Validate zip_code
    if not re.match(zip_pattern, details['zip_code']):
        return False
    
    # Validate state
    if not re.match(state_pattern, details['state']):
        return False
    
    # Validate year_built if present
    if 'year_built' in details and not re.match(year_pattern, details['year_built']):
        return False
    
    # Validate numeric fields
    for field in ['street_number', 'square_footage', 'lot_size']:
        if field in details and not re.match(number_pattern, details[field].replace(' acres', '')):
            return False
    
    # Validate date_extracted if present (simple check for format)
    if 'date_extracted' in details:
        try:
            from datetime import datetime
            datetime.strptime(details['date_extracted'], '%B %d, %Y')
        except ValueError:
            return False
    
    return True
