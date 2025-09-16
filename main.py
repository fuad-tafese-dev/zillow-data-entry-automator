import undetected_chromedriver as uc
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import time

# Configure undetected_chromedriver options
options = uc.ChromeOptions()

# Add arguments to make the browser stealthier
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--start-maximized")
options.add_argument("--disable-extensions")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--disable-infobars")
options.add_argument("--disable-browser-side-navigation")

# Set a realistic user agent
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")

# -------------------- PART 1: SCRAPING ZILLOW --------------------

print("Starting Part 1: Scraping data from Zillow...")

ZILLOW_URL = "https://www.zillow.com/san-francisco-ca/rentals/?searchQueryState=%7B%22pagination%22%3A%7B%7D%2C%22isMapVisible%22%3Atrue%2C%22mapBounds%22%3A%7B%22west%22%3A-122.53907290820312%2C%22east%22%3A-122.32758609179687%2C%22south%22%3A37.70660374673871%2C%22north%22%3A37.84391640339095%7D%2C%22regionSelection%22%3A%5B%7B%22regionId%22%3A20330%2C%22regionType%22%3A6%7D%5D%2C%22filterState%22%3A%7B%22fr%22%3A%7B%22value%22%3Atrue%7D%2C%22fsba%22%3A%7B%22value%22%3Afalse%7D%2C%22fsbo%22%3A%7B%22value%22%3Afalse%7D%2C%22nc%22%3A%7B%22value%22%3Afalse%7D%2C%22cmsn%22%3A%7B%22value%22%3Afalse%7D%2C%22auc%22%3A%7B%22value%22%3Afalse%7D%2C%22fore%22%3A%7B%22value%22%3Afalse%7D%2C%22mp%22%3A%7B%22max%22%3A700%7D%2C%22price%22%3A%7B%22max%22%3A143259%7D%2C%22r4r%22%3A%7B%22value%22%3Atrue%7D%7D%2C%22isListVisible%22%3Atrue%2C%22mapZoom%22%3A12%2C%22usersSearchTerm%22%3A%22San%20Francisco%20CA%22%7D"
GOOGLE_FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSfqogN12YeiQX7HiphH9Rok89BjVPh_ryoZJ5vIhWx-SPqa5A/viewform"

# 1. Start the UNDETECTED WebDriver
print("Launching undetected browser...")
driver = uc.Chrome(options=options, use_subprocess=True)
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

# 2. Navigate to Zillow and wait for dynamic content to load
print("Loading Zillow page...")
driver.get(ZILLOW_URL)

# Use WebDriverWait for a specific element to ensure page is fully loaded
try:
    # Wait for a key element that signifies the page has loaded its listings
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'article[data-test="property-card"]'))
    )
    print("Page loaded successfully.")
except:
    print("Waiting for element timeout, proceeding with default wait...")
    time.sleep(8)  # Fallback sleep

# 3. Get the page source and parse with BeautifulSoup
html_content = driver.page_source
soup = BeautifulSoup(html_content, 'html.parser')

# 4. Find all property listings - CORRECTED SELECTOR
listings = soup.find_all("article", attrs={"data-test": "property-card"})
print(f"Found {len(listings)} property cards")

addresses = []
prices = []
links = []

for listing in listings:
    # Extract Address
    try:
        address_element = listing.find("address")
        address = address_element.get_text().strip() if address_element else "N/A"
    except:
        address = "N/A"
    addresses.append(address)

    # Extract Price
    try:
        price_element = listing.find("span", attrs={"data-test": "property-card-price"})
        price = price_element.get_text().strip().split("/")[0] if price_element else "N/A"
    except:
        price = "N/A"
    prices.append(price)

    # Extract Link
    try:
        link_element = listing.find("a", href=True)
        if link_element:
            link = link_element["href"]
            if link.startswith("/"):
                link = f"https://www.zillow.com{link}"
        else:
            link = "N/A"
    except:
        link = "N/A"
    links.append(link)

# Print results
print(f"Part 1 complete. Successfully scraped {len(addresses)} properties.")
for i in range(len(addresses)):
    print(f"#{i + 1}: {prices[i]} | {addresses[i]} | {links[i]}")

# -------------------- PART 2: FILLING GOOGLE FORM --------------------

print("\nStarting Part 2: Filling Google Form with scraped data...")

# Navigate to Google Form
print("Loading Google Form...")
driver.get(GOOGLE_FORM_URL)

# Wait for form to load
try:
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "form"))
    )
    print("Google Form loaded successfully.")
except:
    print("Form loading timeout, proceeding anyway...")
    time.sleep(3)

# Fill the form for each property
for i in range(len(addresses)):
    try:
        # Wait for form to be ready
        time.sleep(2)

        # Find all input fields
        inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

        # Fill address field (first input)
        if len(inputs) > 0:
            inputs[0].clear()
            inputs[0].send_keys(addresses[i])

        # Fill price field (second input)
        if len(inputs) > 1:
            inputs[1].clear()
            inputs[1].send_keys(prices[i])

        # Fill link field (third input)
        if len(inputs) > 2:
            inputs[2].clear()
            inputs[2].send_keys(links[i])

        # Find and click the submit button
        submit_button = driver.find_element(By.CSS_SELECTOR, "div[role='button'] span")
        submit_button.click()

        print(f"Submitted form for property #{i + 1}")

        # Wait for response confirmation
        time.sleep(2)

        # Check if there's a link to submit another response
        try:
            another_response_link = driver.find_element(By.LINK_TEXT, "Submit another response")
            another_response_link.click()
            time.sleep(2)
        except:
            # If not, navigate back to the form
            driver.get(GOOGLE_FORM_URL)
            time.sleep(3)

    except Exception as e:
        print(f"Error submitting form for property #{i + 1}: {str(e)}")
        # Try to reload the form and continue
        driver.get(GOOGLE_FORM_URL)
        time.sleep(3)

print("All properties have been submitted to the Google Form!")

input("Press enter to quit")
driver.quit()