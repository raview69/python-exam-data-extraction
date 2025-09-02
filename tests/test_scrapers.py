import pytest
from src.scrapers.scrapers import ListPageScraper, DetailPageScraper, ScraperFactory

@pytest.fixture
def headers():
    return {"User-Agent": "test"}

def test_list_scraper(headers, requests_mock):
    mock_html = '''
    <p class="page-summary">Page 1 of 5</p>
    <tr class="table__row">
        <td><a href="/test?appid=1">TP-1</a></td>
    </tr>
    '''
    requests_mock.get('http://test.com', text=mock_html)
    scraper = ListPageScraper(headers)
    entries, total_pages = scraper.scrape('http://test.com')
    assert len(entries) == 1
    assert entries[0]['id'] == 'TP-1'
    assert entries[0]['url'] == 'https://www.melbourne.vic.gov.au/test?appid=1'
    assert total_pages == 5

def test_detail_scraper(headers, requests_mock):
    mock_html = '''
    <table class="pscf-vertical-table">
        <tr><th scope="row">Key</th><td>Value</td></tr>
    </table>
    '''
    requests_mock.get('http://test.com/detail', text=mock_html)
    scraper = DetailPageScraper(headers)
    entry = {'url': 'http://test.com/detail'}
    result = scraper.scrape('http://test.com/detail', entry)
    assert 'key' in result
    assert result['key'] == 'Value'
    assert 'date_scraped' in result

def test_factory():
    factory = ScraperFactory
    list_scraper = factory.create_scraper('list', {})
    assert isinstance(list_scraper, ListPageScraper)
    detail_scraper = factory.create_scraper('detail', {})
    assert isinstance(detail_scraper, DetailPageScraper)
    with pytest.raises(ValueError):
        factory.create_scraper('unknown', {})
