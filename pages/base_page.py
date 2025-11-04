from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(self.driver, self.timeout)

    def go_to_url(self, url):
        self.driver.get(url)

    def wait_and_get_element(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    def wait_and_click_element(self, locator):
        self.wait.until(expected_conditions.element_to_be_clickable(locator))
        self.driver.find_element(*locator).click()

    def set_field(self, locator, text):
        self.wait_and_get_element(locator).send_keys(text)

    def wait_and_get_text_from_element(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.wait_and_get_element(locator).text

    def go_to_next_tab(self):
        next_tab = self.driver.window_handles[-1]
        self.driver.switch_to.window(next_tab)

    def scroll_to_element(self, locator):
        element = self.wait_and_get_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
