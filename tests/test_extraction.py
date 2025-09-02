import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from extraction.extraction import extract_address_components, extract_property_details, validate_property_details

SAMPLE_INPUT = """
PROPERTY DETAILS - ID: PRO-2024-0123
Location: 742 Evergreen Terrace, Springfield, ST 12345, United States
Contact: Jane Doe (Primary) | john.doe@email.com
Additional Details: Built 1983 | Sq Ft: 2,400 | Lot: 0.25 acres
Last Updated: March 15, 2024 by Agent#A552
"""

EXPECTED_ADDRESS = {
    'street_number': '742',
    'street_name': 'Evergreen Terrace',
    'city': 'Springfield',
    'state': 'ST',
    'zip_code': '12345',
    'country': 'United States'
}

EXPECTED_DETAILS = {
    'property_id': 'PRO-2024-0123',
    'contact_name': 'Jane Doe',
    'contact_type': 'Primary',
    'contact_email': 'john.doe@email.com',
    'year_built': '1983',
    'square_footage': '2,400',
    'lot_size': '0.25 acres',
    'date_extracted': 'March 15, 2024',
    **EXPECTED_ADDRESS
}

def test_extract_address_components():
    result = extract_address_components(SAMPLE_INPUT)
    assert result == EXPECTED_ADDRESS

def test_extract_address_components_missing_location():
    input_text = "No location here"
    result = extract_address_components(input_text)
    assert result is None

def test_extract_property_details():
    result = extract_property_details(SAMPLE_INPUT)
    assert result == EXPECTED_DETAILS

def test_extract_property_details_missing_fields():
    input_text = """
PROPERTY DETAILS - ID: PRO-2024-0123
Location: 742 Evergreen Terrace, Springfield, ST 12345, United States
"""
    expected = {
        'property_id': 'PRO-2024-0123',
        **EXPECTED_ADDRESS
    }
    result = extract_property_details(input_text)
    assert result == expected

def test_validate_property_details_valid():
    valid_details = EXPECTED_DETAILS.copy()
    assert validate_property_details(valid_details) is True

def test_validate_property_details_missing_required():
    invalid_details = EXPECTED_DETAILS.copy()
    del invalid_details['property_id']
    assert validate_property_details(invalid_details) is False

def test_validate_property_details_invalid_email():
    invalid_details = EXPECTED_DETAILS.copy()
    invalid_details['contact_email'] = 'invalid_email'
    assert validate_property_details(invalid_details) is False

def test_validate_property_details_invalid_zip():
    invalid_details = EXPECTED_DETAILS.copy()
    invalid_details['zip_code'] = '1234'
    assert validate_property_details(invalid_details) is False

def test_validate_property_details_invalid_state():
    invalid_details = EXPECTED_DETAILS.copy()
    invalid_details['state'] = 'S'
    assert validate_property_details(invalid_details) is False

def test_validate_property_details_invalid_year():
    invalid_details = EXPECTED_DETAILS.copy()
    invalid_details['year_built'] = 'abc'
    assert validate_property_details(invalid_details) is False

def test_validate_property_details_invalid_number():
    invalid_details = EXPECTED_DETAILS.copy()
    invalid_details['square_footage'] = 'abc'
    assert validate_property_details(invalid_details) is False

def test_validate_property_details_invalid_date():
    invalid_details = EXPECTED_DETAILS.copy()
    invalid_details['date_extracted'] = 'Invalid Date'
    assert validate_property_details(invalid_details) is False
