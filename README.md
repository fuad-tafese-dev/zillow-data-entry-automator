# Zillow Data Entry Automator

A Python automation script that scrapes San Francisco rental listings from a Zillow-Clone page with Requests and BeautifulSoup, extracts each property's address, price, and link, and then uses Selenium to enter every listing into a Google Form, one submission per property — turning a manual copy-paste data-entry task into a single run that fills a Google Sheet (via the form's responses).

## Features
- Scrapes property addresses, monthly prices, and listing links from the Zillow-Clone search page using BeautifulSoup (`data-test` selectors), with browser-like request headers
- Cleans price text (removing `/mo`, `+`, and similar suffixes) before saving
- Automates Chrome with Selenium: opens the Google Form, fills the address, price, and link fields for each listing, submits, and clicks "Submit another response" to repeat
- Prints progress for each property added and closes the browser when finished

## Tech stack
- Python (`requests`, `beautifulsoup4`, `selenium`)
- BeautifulSoup for HTML parsing
- Selenium WebDriver with Chrome (kept open after the run via the `detach` option)
- Google Forms as the data-entry target

## How it works
1. `main.py` fetches the Zillow-Clone page and parses the listing cards.
2. It builds three parallel lists: addresses, prices, and links.
3. It launches Chrome, opens the Google Form, and for each listing types the address, price, and link into the form fields and submits.
4. After each submission it follows "Submit another response" and continues until all listings are entered.

## Setup and run
There is no `requirements.txt` in this repository; install the packages the code imports. You also need Google Chrome installed for Selenium.

```bash
pip install requests beautifulsoup4 selenium
```

```bash
git clone https://github.com/fuad-tafese-dev/zillow-data-entry-automator.git
cd zillow-data-entry-automator
python main.py
```

The script reads the `ZILLOW_CLONE_URL` and `GOOGLE_FORM_URL` constants at the top of `main.py` — update them to your own clone page and Google Form before running. Note the form field XPaths in the script match the original form's layout, so adjust them if your form differs.

## Author
Fuad Tafese — github.com/fuad-tafese-dev
