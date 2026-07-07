"""ProductsPage — 商品列表页"""
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductsPage(BasePage):
    """SauceDemo 商品列表页面"""

    # --- 页面元素定位器 ---
    PAGE_TITLE          = (By.CLASS_NAME, "title")
    PRODUCT_ITEMS       = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAMES       = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES      = (By.CLASS_NAME, "inventory_item_price")
    SORT_DROPDOWN       = (By.CLASS_NAME, "product_sort_container")
    ADD_TO_CART_BTN     = (By.CSS_SELECTOR, "button[id^='add-to-cart']")
    REMOVE_BTN          = (By.CSS_SELECTOR, "button[id^='remove']")
    CART_BADGE          = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK           = (By.CLASS_NAME, "shopping_cart_link")
    BURGER_MENU         = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK         = (By.ID, "logout_sidebar_link")

    # --- 排序选项值 ---
    SORT_AZ       = "az"        # Name (A to Z)
    SORT_ZA       = "za"        # Name (Z to A)
    SORT_PRICE_LO = "lohi"      # Price (low to high)
    SORT_PRICE_HI = "hilo"      # Price (high to low)

    # --- 页面操作 ---

    @allure.step("获取页面标题")
    def get_page_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    @allure.step("获取商品总数")
    def get_product_count(self) -> int:
        return self.count(self.PRODUCT_ITEMS)

    @allure.step("获取所有商品名称")
    def get_all_product_names(self) -> list:
        elements = self.find_all(self.PRODUCT_NAMES)
        return [el.text for el in elements]

    @allure.step("获取所有商品价格")
    def get_all_product_prices(self) -> list:
        elements = self.find_all(self.PRODUCT_PRICES)
        return [float(el.text.replace("$", "")) for el in elements]

    @allure.step("添加第 {index} 个商品到购物车")
    def add_product_to_cart(self, index: int = 0):
        """添加指定索引的商品到购物车（从0开始）"""
        buttons = self.find_all(self.ADD_TO_CART_BTN)
        if index < len(buttons):
            buttons[index].click()

    @allure.step("添加第1个商品到购物车（快捷）")
    def add_first_product(self):
        self.add_product_to_cart(0)

    @allure.step("添加多个商品到购物车")
    def add_products_to_cart(self, *indices):
        """批量添加，如 add_products_to_cart(0, 1, 2)"""
        for i in indices:
            self.add_product_to_cart(i)

    @allure.step("获取购物车角标数量")
    def get_cart_badge_count(self) -> int:
        if self.is_displayed(self.CART_BADGE, timeout=2):
            return int(self.get_text(self.CART_BADGE))
        return 0

    @allure.step("点击购物车图标进入购物车页面")
    def go_to_cart(self):
        self.click(self.CART_LINK)
        from pages.cart_page import CartPage
        return CartPage(self.driver)

    @allure.step("切换排序方式: {sort_value}")
    def sort_by(self, sort_value: str):
        """切换商品排序方式，使用类常量 SORT_AZ / SORT_PRICE_LO 等"""
        from selenium.webdriver.support.ui import Select
        select = Select(self.find(self.SORT_DROPDOWN))
        select.select_by_value(sort_value)

    @allure.step("点击侧边菜单 → 登出")
    def logout(self):
        """通过汉堡菜单登出，返回 LoginPage"""
        self.click(self.BURGER_MENU)
        self.wait_clickable(self.LOGOUT_LINK).click()
        from pages.login_page import LoginPage
        return LoginPage(self.driver)
