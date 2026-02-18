import csv
from config import AMAZON_URL, SEARCH_ITEM, TARGET_PRICE

from utils.browser import get_driver
from utils.file_utils import create_folders
from utils.logger import get_logger

from pages.home_page import HomePage
from pages.result_page import ResultsPage

def save_to_csv(data, filename):
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["Title", "Price", "Rating", "Link"])
        writer.writeheader()
        writer.writerows(data)

def run():
    create_folders()
    logger = get_logger("amazon_tracker")

    logger.info("Starting Amazon Price Tracker Automation...")

    driver = get_driver()
    driver.get(AMAZON_URL)

    try:
        logger.info(f"Opening: {AMAZON_URL}")

        home = HomePage(driver)
        logger.info(f"Searching product: {SEARCH_ITEM}")
        home.search_product(SEARCH_ITEM)

        results = ResultsPage(driver)
        logger.info("Extracting product data...")
        data = results.get_products_data(limit=10)

        save_to_csv(data, "output/amazon_products.csv")
        logger.info("Saved CSV: output/amazon_products.csv")

        # Price drop check
        for item in data:
            if item["Price"] != 0 and item["Price"] < TARGET_PRICE:
                logger.info("🔥 PRICE DROP ALERT FOUND!")
                logger.info(item)

        driver.save_screenshot("output/screenshots/results.png")
        logger.info("Screenshot saved: output/screenshots/results.png")

    except Exception as e:
        logger.error(f"❌ Error: {e}")
        driver.save_screenshot("output/screenshots/error.png")

    finally:
        driver.quit()
        logger.info("Automation completed and browser closed.")

if __name__ == "__main__":
    run()
