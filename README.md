# Planning Permit Scraper

This project scrapes saves it to JSON, CSV, and XLSX files in the `data/output` directory.

## Requirements

- Python 3.10 or later
- Dependencies listed in `requirements.txt`

## Installation

1. Clone the repository:

   ```
   git clone https://github.com/raview69/python-exam-web-scraping.git
   cd python-exam-web-scraping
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

Run the main script to scrape the data:

```
python src/main.py
```

This will:

- Scrape the list of planning permits from the specified date range (configurable in `main.py`).
- Fetch detailed information for each permit.
- Save the results to:
  - `data/output/list_entries.json`, `.csv`, `.xlsx` (list of entries)
  - `data/output/permits.json`, `.csv`, `.xlsx` (detailed permits)

Note: The date range is currently set to "14/08/2025" to "18/08/2025" in `main.py`. Adjust the `params` dictionary to change the search criteria.

## Testing

Run tests using pytest:

```
pytest tests/
```

## Project Structure

- `src/`: Source code for scrapers, utilities, etc.
- `data/`: Input and output data files.
- `tests/`: Unit tests.
- `dags/`: Airflow DAGs (currently empty).

For more details, see the source code in `src/main.py` and `src/scrapers/scrapers.py`.
