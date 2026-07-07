"""BasePage — 所有页面对象的基类，封装通用 Selenium 操作"""
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config.config import EXPLICIT_WAIT
from utils.logger import log


class BasePage:
    """页面基类：封装等待、查找、点击、输入等通用操作"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)

    # ==================== 元素定位 ====================

    def find(self, locator):
        """查找单个元素（隐式等待）"""
        try:
            return self.driver.find_element(*locator)
        except NoSuchElementException:
            log.error(f"未找到元素: {locator}")
            raise

    def find_all(self, locator):
        """查找所有匹配元素"""
        return self.driver.find_elements(*locator)

    def wait_visible(self, locator):
        """显式等待元素可见"""
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            log.error(f"等待元素可见超时: {locator}")
            raise

    def wait_clickable(self, locator):
        """显式等待元素可点击"""
        try:
            return self.wait.until(EC.element_to_be_clickable(locator))
        except TimeoutException:
            log.error(f"等待元素可点击超时: {locator}")
            raise

    def is_displayed(self, locator, timeout=3):
        """判断元素是否可见（不会抛异常）"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    # ==================== 页面操作 ====================

    @allure.step("点击元素: {locator}")
    def click(self, locator):
        self.wait_clickable(locator).click()
        log.info(f"点击: {locator}")

    @allure.step("输入文本: {locator} -> '{text}'")
    def fill(self, locator, text):
        element = self.wait_visible(locator)
        element.clear()
        element.send_keys(text)
        log.info(f"输入: {locator} -> '{text}'")

    @allure.step("获取文本: {locator}")
    def get_text(self, locator):
        text = self.wait_visible(locator).text
        log.info(f"文本: {locator} -> '{text}'")
        return text

    @allure.step("获取当前页面 URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("打开页面: {url}")
    def open(self, url):
        self.driver.get(url)
        log.info(f"打开页面: {url}")

    @allure.step("获取元素数量: {locator}")
    def count(self, locator):
        return len(self.find_all(locator))

    def scroll_to(self, locator):
        """滚动到指定元素"""
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
