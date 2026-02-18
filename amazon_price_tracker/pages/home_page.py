from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from utils.wait_utils import wait_visible

class HomePage:
    def __init__(self, driver):
        self.driver = driver

    search_box = (By.ID, "twotabsearchtextbox")

    def search_product(self, product_name):
        box = wait_visible(self.driver, self.search_box, timeout=15)
        box.clear()
        box.send_keys(product_name)
        box.send_keys(Keys.ENTER)
