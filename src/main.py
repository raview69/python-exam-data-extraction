import json
import pandas as pd
import os
from multiprocessing import Pool
from scrapers.scrapers import ScraperFactory


headers3 = {
    "accept": "*/*",
    "accept-language": "en-US,en;q=0.8",
    "priority": "u=1, i",
    "referer": "https://www.melbourne.vic.gov.au",
    "sec-ch-ua": '"Not(A:Brand";v="99", "Brave";v="133", "Chromium";v="133"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"macOS"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "sec-gpc": "1",
    "sentry-trace": "325030b0d491484a87760ef5fcbe9679-beb402c3220a8927-0",
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36",
}


# Pagination implementation
base_url = "https://www.melbourne.vic.gov.au/planning-permit-register-search-results"

# Base params for the list page, can be overridden by the user
params = {
    "permit": "",
    "startno": "",
    "endno": "",
    "prop": "",
    "addresssub": "0",
    "std": "",
    "end": "",
    "DecStd": "14/08/2025",
    "DecEnd": "18/08/2025",
    "AdvertisingOnly": "",
}


# Move scrape_detail outside

def scrape_detail(entry):
    detail_scraper = ScraperFactory.create_scraper('detail', headers3)
    return detail_scraper.scrape(entry['url'], entry)

if __name__ == '__main__':
    data = []
    initial_url = base_url + "?" + "&".join(f"{k}={v}" for k,v in params.items())
    list_scraper = ScraperFactory.create_scraper('list', headers3)
    entries, total_pages = list_scraper.scrape(initial_url)

    for page in range(2, total_pages + 1):  # Start from 2 since 1 is already scraped
        page_params = params.copy()
        page_params["page"] = str(page)
        page_url = base_url + "?" + "&".join(f"{k}={v}" for k,v in page_params.items())
        page_entries, _ = list_scraper.scrape(page_url)
        entries.extend(page_entries)



    # Now use multiprocessing to scrape details
    with Pool(processes=4) as pool:
        data = pool.map(scrape_detail, entries)

    os.makedirs('data/output', exist_ok=True)

    # Save list entries separately
    with open('data/output/list_entries.json', 'w') as f:
        json.dump(entries, f)

    # Save list to CSV and XLSX
    list_df = pd.DataFrame(entries)
    list_df.to_csv('data/output/list_entries.csv', index=False)
    list_df.to_excel('data/output/list_entries.xlsx', index=False)

    # Save to JSON
    with open('data/output/permits.json', 'w') as f:
        json.dump(data, f)

    # Save to CSV and XLSX using pandas
    df = pd.DataFrame(data)
    df.to_csv('data/output/permits.csv', index=False)
    df.to_excel('data/output/permits.xlsx', index=False)

    print(f"Extracted {len(data)} permits and saved to files.")

