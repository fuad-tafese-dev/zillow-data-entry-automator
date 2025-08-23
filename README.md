# 🏠 Zillow Data Entry Automator

A Python bot that automates the tedious task of scraping real estate listings from Zillow and populating a Google Form with the data. The final output is a clean, ready-to-share Google Sheet, effectively automating a common data entry job.

## 🚀 Features

- **Web Scraping:** Uses `BeautifulSoup` and `Requests` to extract property details (Address, Price, Link) from Zillow search results.
- **Browser Automation:** Uses `Selenium` to automatically fill out a Google Form with the scraped data.
- **Error Handling:** Includes basic error handling to skip problematic listings and continue running.
- **Simple Setup:** Easy-to-follow instructions to get the bot running in minutes.

## 📦 Prerequisites

Before running this script, ensure you have the following:

1.  **Python 3.x** installed on your system.
2.  **Google Chrome** browser.
3.  A **Google Account** to create a form.

## ⚙️ Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/zillow-data-entry-automator.git
    cd zillow-data-entry-automator
    ```

2.  **Install the required Python libraries:**
    ```bash
    pip install -r requirements.txt
    ```
    *The `requirements.txt` file should contain:*
    ```txt
    beautifulsoup4
    requests
    selenium
    ```

3.  **Download ChromeDriver:**
    - Visit the [ChromeDriver download page](https://sites.google.com/chromium.org/driver/).
    - Download the version that matches your installed version of Google Chrome.
    - Place the downloaded `chromedriver` executable in the project folder or note its path.

## 🛠️ Setup & Configuration

### 1. Get Your Zillow URL
- Go to [Zillow.com](https://www.zillow.com/).
- Manually apply all your search filters (e.g., location, price, bedrooms).
- Copy the full URL from the address bar once the results load.
- Paste this URL into the script as the `ZILLOW_URL` variable.

### 2. Create Your Google Form
- Create a new Google Form.
- Add three questions:
  1.  **Short answer:** "What is the address of the property?"
  2.  **Short answer:** "What is the price per month?"
  3.  **Short answer:** "What is the link to the property?"
- Open the live form and copy its URL.
- Paste this URL into the script as the `GOOGLE_FORM_URL` variable.

### 3. Update the Script (CRITICAL)
You must inspect the webpages and update the element selectors in the script for it to work.

- **For Zillow Selectors:** Right-click on a property's price/address on your results page and "Inspect" to find the current HTML class names. Update the `soup.find()` commands accordingly.
- **For Google Form Selectors:** Inspect the input fields on your form to confirm their `aria-label` or `name` attributes. Update the `driver.find_element()` commands.

### 4. Set the ChromeDriver Path
Edit the line in the script that creates the WebDriver to point to your `chromedriver` location:
```python
driver = webdriver.Chrome(executable_path='./chromedriver') # If it's in the project folder
# or
driver = webdriver.Chrome(executable_path='C:/PATH/TO/chromedriver.exe') # Full path for Windows
