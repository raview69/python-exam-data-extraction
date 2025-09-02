# Property Details Extraction

This project extracts key-value pairs and address components from property detail text blocks and saves the extracted data to JSON, CSV, and XLSX files in the `data/output` directory.

## Requirements

- Python 3.10 or later
- Dependencies listed in `requirements.txt`

## Installation

1. Clone the repository:

   ```
   git clone https://github.com/raview69/python-exam-data-extraction.git
   cd python-exam-data-extraction
   ```

2. Create and activate a virtual environment (optional but recommended):

   ```
   python -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or venv\Scripts\activate on Windows
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

Run the main script to extract data from simulated large dataset using multiprocessing:

```
python src/main.py
```

This will:

- Extract property details including address components from a list of sample texts in parallel.
- Print the first extracted data.
- Save the results to:
  - `data/output/property_details.json`
  - `data/output/property_details.csv`
  - `data/output/property_details.xlsx`

The sample input is defined in `src/main.py`. You can modify the `input_list` to process different text blocks or load from a file.

## Testing

Run tests using pytest:

```

```
