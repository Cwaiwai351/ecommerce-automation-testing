"""CheckoutPage — 结算页面（填写信息 → 确认 → 完成）"""
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """SauceDemo 结算流程：Step 1 填写信息 → Step 2 确认 → 完成"""

    # --- Step 1: 填写收货信息 ---
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT  = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BTN     = (By.ID, "continue")
    CANCEL_BTN       = (By.ID, "cancel")
    ERROR_MESSAGE    = (By.CSS_SELECTOR, "[data-test='error']")

    # --- Step 2: 确认订单 ---
    PAGE_TITLE       = (By.CLASS_NAME, "title")
    SUMMARY_ITEMS    = (By.CLASS_NAME, "cart_item")
    SUBTOTAL_LABEL   = (By.CLASS_NAME, "summary_subtotal_label")
    TAX_LABEL        = (By.CLASS_NAME, "summary_tax_label")
    TOTAL_LABEL      = (By.CLASS_NAME, "summary_total_label")
    FINISH_BTN       = (By.ID, "finish")

    # --- Step 3: 完成页 ---
    COMPLETE_HEADER  = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT    = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BTN    = (By.ID, "back-to-products")

    # --- 页面操作 ---

    @allure.step("填写收货信息: {first_name}, {last_name}, {postal_code}")
    def fill_shipping_info(self, first_name: str, last_name: str, postal_code: str):
        """Step 1: 填写收货信息并点 Continue"""
        self.fill(self.FIRST_NAME_INPUT, first_name)
        self.fill(self.LAST_NAME_INPUT, last_name)
        self.fill(self.POSTAL_CODE_INPUT, postal_code)
        self.click(self.CONTINUE_BTN)
        return self

    @allure.step("获取错误提示信息")
    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    @allure.step("获取确认页商品数量")
    def get_summary_item_count(self) -> int:
        return self.count(self.SUMMARY_ITEMS)

    @allure.step("获取小计金额")
    def get_subtotal(self) -> float:
        text = self.get_text(self.SUBTOTAL_LABEL)
        return float(text.replace("Item total: $", ""))

    @allure.step("获取总金额")
    def get_total(self) -> float:
        text = self.get_text(self.TOTAL_LABEL)
        return float(text.replace("Total: $", ""))

    @allure.step("点击 Finish 完成订单")
    def finish_order(self):
        """Step 2: 点击 Finish 按钮完成下单"""
        self.click(self.FINISH_BTN)
        return self

    @allure.step("获取订单完成标题")
    def get_complete_header(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)

    @allure.step("获取订单完成描述")
    def get_complete_text(self) -> str:
        return self.get_text(self.COMPLETE_TEXT)

    @allure.step("检查订单是否成功完成")
    def is_order_complete(self) -> bool:
        return self.is_displayed(self.COMPLETE_HEADER)

    @allure.step("点击 Back Home 返回商品页")
    def back_to_products(self):
        self.click(self.BACK_HOME_BTN)
        from pages.products_page import ProductsPage
        return ProductsPage(self.driver)
