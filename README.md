# Smart Price Comparison Tool

This workspace contains two Streamlit apps for scraping product prices from Amazon and Flipkart:

- `app.py` — uses requests + BeautifulSoup (no browser required).
- `app_selenium.py` — uses Selenium + Chrome WebDriver for dynamic scraping.

## Prerequisites
- Python 3.8+ installed and on PATH.
- Google Chrome installed (required only for `app_selenium.py`).
- Windows PowerShell (instructions below use PowerShell syntax).

## Setup (PowerShell)
1. Open a PowerShell prompt and change to the project folder:

```powershell
cd C:\Users\somya\OneDrive\Desktop\scrapper
```

2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If you see an execution policy error when activating, run (as admin) or change for current session:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
# then activate again
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Note: `webdriver-manager` will download a matching ChromeDriver automatically when running `app_selenium.py`.

## Run the Streamlit apps

- Run the simple scraper (requests + BeautifulSoup):

```powershell
streamlit run app.py
```

- Run the Selenium-based scraper (requires Chrome):

```powershell
streamlit run app_selenium.py
```

Streamlit will open a browser window with the UI, or show a local URL in the terminal (e.g., http://localhost:8501).

## Troubleshooting
- If you get errors about ChromeDriver or browser version mismatches, ensure Chrome is up-to-date. `webdriver-manager` should fetch a compatible driver, but on some systems you may need to install Chrome compatible with the driver.
- If the scraping returns 'N/A' for titles/prices, site structure may have changed or anti-bot measures are blocking requests. For `app.py`, try using headers with a more complete User-Agent string.
- If Streamlit doesn't start, ensure the virtual environment is activated and `streamlit` is installed.

## Notes
- Scraping e-commerce sites may violate their terms of service and may be blocked. Use responsibly.
- `app.py` relies on HTML structure that may change. Consider adding error handling or an official API if available.
