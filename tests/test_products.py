"""测试模块: 商品浏览与排序
覆盖场景:
  1. 商品列表正常加载（数量 > 0）
  2. 价格升序排序
  3. 名称降序排序
  4. 添加商品后购物车角标更新
  5. 商品详情页跳转（如有）
"""
import allure
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from config.config import TEST_USERS


@allure.feature("商品浏览与排序")
class TestProducts:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """每个测试前登录"""
        user = TEST_USERS["standard_user"]
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(user["username"], user["password"])
        self.products = ProductsPage(driver)

    @allure.story("商品列表加载")
    @allure.title("登录后商品列表正常加载 - 应展示至少1件商品")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_product_list_loaded(self, driver):
        """验证登录后商品列表非空"""
        count = self.products.get_product_count()
        assert count > 0, f"商品列表不应为空，实际: {count}"
        allure.attach(str(count), "商品数量", allure.attachment_type.TEXT)

    @allure.story("商品排序")
    @allure.title("按价格从低到高排序 - 验证升序")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_sort_by_price_low_to_high(self, driver):
        """验证价格升序排序正确"""
        self.products.sort_by(ProductsPage.SORT_PRICE_LO)
        prices = self.products.get_all_product_prices()
        assert prices == sorted(prices), f"价格应为升序排列，实际: {prices}"

    @allure.story("商品排序")
    @allure.title("按名称从Z到A排序 - 验证降序")
    @allure.severity(allure.severity_level.NORMAL)
    def test_sort_by_name_z_to_a(self, driver):
        """验证名称降序排序正确"""
        self.products.sort_by(ProductsPage.SORT_ZA)
        names = self.products.get_all_product_names()
        assert names == sorted(names, reverse=True), \
            f"名称应为降序排列，第一个: {names[0] if names else 'N/A'}"

    @allure.story("商品排序")
    @allure.title("按价格从高到低排序 - 验证降序")
    @allure.severity(allure.severity_level.NORMAL)
    def test_sort_by_price_high_to_low(self, driver):
        """验证价格降序排序正确"""
        self.products.sort_by(ProductsPage.SORT_PRICE_HI)
        prices = self.products.get_all_product_prices()
        assert prices == sorted(prices, reverse=True), \
            f"价格应为降序排列，实际: {prices}"

    @allure.story("购物车角标")
    @allure.title("添加1件商品后购物车角标显示 '1'")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_cart_badge_after_add(self, driver):
        """验证添加商品后角标数量正确更新"""
        assert self.products.get_cart_badge_count() == 0, "初始角标应为0"
        self.products.add_first_product()
        assert self.products.get_cart_badge_count() == 1, "添加1件后角标应为1"

    @allure.story("购物车角标")
    @allure.title("添加多件商品后角标数量正确")
    @allure.severity(allure.severity_level.NORMAL)
    def test_cart_badge_multiple_add(self, driver):
        """添加3件商品，验证角标=3"""
        self.products.add_products_to_cart(0, 1, 2)
        assert self.products.get_cart_badge_count() == 3, "添加3件后角标应为3"
