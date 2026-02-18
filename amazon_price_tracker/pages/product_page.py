from selenium.webdriver.common.by import By
from utils.wait_utils import wait_visible

class ProductPage:
    def __init__(self, driver):
        self.driver = driver

    product_title = (By.ID, "productTitle")
    product_price = (By.CSS_SELECTOR, "span.a-price-whole")

    def get_title(self):
        return wait_visible(self.driver, self.product_title, timeout=15).text.strip()

    def get_price(self):
        try:
            price_text = wait_visible(self.driver, self.product_price, timeout=20).text
            return int(price_text.replace(",", "").replace(".", "").strip())
        except:
            return 0
