# scraper.py
import csv
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# ---------- CONFIGURATION ----------
URL = "https://books.toscrape.com/"
OUTPUT_FILE = "results.csv"

# ---------- SCRAPER FUNCTION ----------
def scrape_books():
    # 1. Setup Chrome WebDriver (auto-installs if not available)
    driver = webdriver.Chrome()

    # 2. Open the website
    driver.get(URL)
    driver.maximize_window()
    print("Scraping books...")
    # 3. Prepare CSV file
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Price"])  # header row

        # 4. Loop through pages
        while True:
            # Wait until book titles are visible
            WebDriverWait(driver, 10).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".product_pod"))
            )

            # Get book items
            books = driver.find_elements(By.CSS_SELECTOR, ".product_pod")

            for book in books:
                title = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
                price = book.find_element(By.CSS_SELECTOR, ".price_color").text
                writer.writerow([title, price])

            # 5. Check if "next" button exists
            try:
                next_button = driver.find_element(By.CSS_SELECTOR, ".next a")
                next_button.click()
                time.sleep(1)  # small delay for page transition
            except:
                print("No more pages. Scraping finished.")
                break

    driver.quit()

if __name__ == "__main__":
    print("🚀 Starting scraper...")
    scrape_books()
    print(f"✅ Scraping complete. Results saved in {OUTPUT_FILE}")
