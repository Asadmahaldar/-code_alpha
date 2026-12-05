# CodeAlpha Web Scraping

## Project
Web Scraping and Dataset Creation using Python, Requests, BeautifulSoup and Pandas.

## Objective
Extract book title, price, availability and rating from the public Books to Scrape practice website and save the information as a CSV dataset.

## Website
https://books.toscrape.com/

The website is a demo website created for web-scraping practice. It currently lists 1000 results across 50 pages.

## Technologies
- Python
- Requests
- BeautifulSoup
- Pandas
- CSV

## How to Run

1. Install Python.
2. Open a terminal in this project folder.
3. Install dependencies:

```bash
pip install requests beautifulsoup4 pandas
```

4. Run:

```bash
python web_scraping_task1.py
```

The script follows the website's Next-page links and creates `books_scraped_dataset.csv`.

## Included Dataset

`books_scraped_dataset.csv` contains a genuine first-page snapshot captured on 23 August 2026 from the live Books to Scrape website. The Python program is designed to scrape all available pages when executed.

## Files
- `web_scraping_task1.py` - complete scraper
- `books_scraped_dataset.csv` - collected first-page snapshot
- `Task_1_Web_Scraping_Report.pdf` - project report

## Result
The scraper extracts structured book information from HTML and converts it into a CSV dataset suitable for further analysis.

## Responsible Scraping
This project uses a website explicitly intended for web-scraping practice and includes a small delay between page requests.
