# Zillow Data Entry Automator

This project was my first time combining web scraping with browser automation, and honestly it taught me a lot. The problem is simple: there is a page with rental listings in San Francisco (it is a Zillow clone made for a course), and I wanted all of those listings saved in a Google Sheet without copying them one by one by hand.

So the script does it in two steps. First, BeautifulSoup reads the page and collects the address, the price and the link for every property. The prices needed some cleaning because they come with things like "/mo" at the end. Then Selenium opens Chrome, goes to my Google Form, and types each listing into the form and submits it. After each submission it clicks "Submit another response" and does the next one, until the list is finished.

Watching the browser fill the form by itself the first time was a great feeling. The fragile part is the form part, because I used XPaths to find the fields. If Google changes the form layout, those will break. That is something I would do differently now, maybe with better selectors.

## Running it

You need Python and Google Chrome installed. There is no requirements file, so install the packages like this:

```
pip install requests beautifulsoup4 selenium
```

The two links the script uses are at the top of `main.py`: `ZILLOW_CLONE_URL` and `GOOGLE_FORM_URL`. Change them to your own page and your own form. Just remember the form fields in the code match my form, so if your form is different you also need to change the XPaths.

```
python main.py
```

Fuad Tafese — github.com/fuad-tafese-dev
