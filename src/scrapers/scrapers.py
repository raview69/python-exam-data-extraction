import requests
from bs4 import BeautifulSoup
import datetime

class Scraper:
    def __init__(self, headers):
        self.headers = headers

    def scrape(self, url):
        raise NotImplementedError

class ListPageScraper(Scraper):
    def scrape(self, url):
        response = requests.get(url, headers=self.headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        entries = []
        table_rows = soup.find_all('tr', class_='table__row')
        for row in table_rows:
            cells = row.find_all('td')
            if cells:
                link = cells[0].find('a')
                if link:
                    permit_id = link.text.strip()
                    details_url = 'https://www.melbourne.vic.gov.au' + link['href']
                    entries.append({'id': permit_id, 'url': details_url, 'date_collected': datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')})
        # Extract total pages
        total_pages = 1
        page_summary = soup.find('p', class_='page-summary')
        if page_summary:
            summary_text = page_summary.text.strip()
            if ' of ' in summary_text:
                total_pages = int(summary_text.split(' of ')[1])
        return entries, total_pages

class DetailPageScraper(Scraper):
    def scrape(self, url, entry):
        response = requests.get(url, headers=self.headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        detail_table = soup.find('table', class_='pscf-vertical-table')
        if detail_table:
            for row in detail_table.find_all('tr'):
                th = row.find('th', scope='row')
                td = row.find('td')
                if th and td and th.text.strip():
                    key = th.text.strip().replace(' ', '_').lower()
                    value = td.text.strip()
                    entry[key] = value
        entry['date_scraped'] = datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')
        return entry

class ScraperFactory:
    @staticmethod
    def create_scraper(scraper_type, headers):
        if scraper_type == 'list':
            return ListPageScraper(headers)
        elif scraper_type == 'detail':
            return DetailPageScraper(headers)
        else:
            raise ValueError("Unknown scraper type")
