from selenium.webdriver.common.by import By
from utils.wait_utils import wait_visible

class ResultsPage:
    def __init__(self, driver):
        self.driver = driver

    products = (By.CSS_SELECTOR, "div[data-component-type='s-search-result']")

    def get_products_data(self, limit=15):
        
        wait_visible(self.driver, self.products, timeout=15)
        product_blocks = self.driver.find_elements(*self.products)

        items = []

        for p in product_blocks:
          
            if len(items) >= limit:
                break

            try:
                price_whole = p.find_element(By.CSS_SELECTOR, ".a-price-whole").text
                
                price = int(price_whole.replace(",", "").replace(".", "").strip())
            except:
                price = 0

           
            if price == 0 or price >= 60000:
                continue 

            
            try:
                title = p.find_element(By.CSS_SELECTOR, "h2 span").text.strip()
            except:
                title = "N/A"

            try:
                rating = p.find_element(By.CSS_SELECTOR, ".a-icon-alt").text.strip()
            except:
                rating = "N/A"

            try:
                link = p.find_element(By.CSS_SELECTOR, "h2 a").get_attribute("href")
            except:
                link = "N/A"

            
            items.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Link": link
            })

        return items
    