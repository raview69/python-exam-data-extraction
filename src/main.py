import json
import pandas as pd
import os
from extraction.extraction import extract_address_components
from extraction.extraction import extract_property_details
from multiprocessing import Pool





if __name__ == '__main__':

    sample_input = """
PROPERTY DETAILS - ID: PRO-2024-0123
Location: 742 Evergreen Terrace, Springfield, ST 12345, United States
Contact: Jane Doe (Primary) | john.doe@email.com
Additional Details: Built 1983 | Sq Ft: 2,400 | Lot: 0.25 acres
Last Updated: March 15, 2024 by Agent#A552
"""

    input_list = [sample_input] * 50  # Simulate large dataset

    with Pool() as p:
        details_list = p.map(extract_property_details, input_list)

    print("Extracted Property Details (first one):")
    print(details_list[0])

    # Save to files
    output_dir = 'data/output'
    os.makedirs(output_dir, exist_ok=True)
    
    df = pd.DataFrame(details_list)
    
    csv_path = os.path.join(output_dir, 'property_details.csv')
    df.to_csv(csv_path, index=False)
    print(f"Saved to {csv_path}")
    
    xlsx_path = os.path.join(output_dir, 'property_details.xlsx')
    df.to_excel(xlsx_path, index=False)
    print(f"Saved to {xlsx_path}")
    
    json_path = os.path.join(output_dir, 'property_details.json')
    with open(json_path, 'w') as f:
        json.dump(details_list, f, indent=4)
    print(f"Saved to {json_path}")


