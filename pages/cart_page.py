"""CartPage — 购物车页面"""
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """SauceDemo 购物车页面"""

    # --- 页面元素定位器 ---
    PAGE_TITLE       = (By.CLASS_NAME, "title")
    CART_ITEMS       = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES       = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BUTTONS   = (By.CSS_SELECTOR, "button[id^='remove']")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT_BTN     = (By.ID, "checkout")

    # --- 页面操作 ---

    @allure.step("获取购物车中商品数量")
    def get_item_count(self) -> int:
        return self.count(self.CART_ITEMS)

    @allure.step("获取购物车中所有商品名称")
    def get_item_names(self) -> list:
        return [el.text for el in self.find_all(self.ITEM_NAMES)]

    @allure.step("移除第 {index} 个商品")
    def remove_item(self, index: int = 0):
        buttons = self.find_all(self.REMOVE_BUTTONS)
        if index < len(buttons):
            buttons[index].click()

    @allure.step("检查购物车是否为空")
    def is_cart_empty(self) -> bool:
        return self.get_item_count() == 0

    @allure.step("点击 Continue Shopping 返回商品页")
    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)
        from pages.products_page import ProductsPage
        return ProductsPage(self.driver)

    @allure.step("点击 Checkout 进入结算页面")
    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BTN)
        from pages.checkout_page import CheckoutPage
        return CheckoutPage(self.driver)
