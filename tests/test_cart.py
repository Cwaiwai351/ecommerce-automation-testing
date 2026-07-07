"""测试模块: 购物车功能
覆盖场景:
  1. 添加商品到购物车后能在购物车中看到
  2. 移除商品后购物车更新
  3. 空购物车时显示空状态
  4. Continue Shopping 返回商品页
"""
import allure
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from config.config import TEST_USERS


@allure.feature("购物车功能")
class TestCart:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """每个测试前登录"""
        user = TEST_USERS["standard_user"]
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(user["username"], user["password"])
        self.products = ProductsPage(driver)

    @allure.story("添加商品到购物车")
    @allure.title("添加1件商品 - 购物车中应有1件且名称一致")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_add_item_appears_in_cart(self, driver):
        """添加商品→进入购物车→验证商品名称一致"""
        product_names = self.products.get_all_product_names()
        first_product = product_names[0]
        self.products.add_first_product()

        cart = self.products.go_to_cart()
        assert cart.get_item_count() == 1, "购物车应有1件商品"
        assert first_product in cart.get_item_names(), \
            f"购物车中应包含 '{first_product}'"

    @allure.story("移除购物车商品")
    @allure.title("添加后移除 - 购物车应变空")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_remove_item_from_cart(self, driver):
        """添加→进入购物车→移除→验证购物车为空"""
        self.products.add_first_product()
        cart = self.products.go_to_cart()
        assert cart.get_item_count() == 1

        cart.remove_item(0)
        assert cart.is_cart_empty(), "移除后购物车应为空"

    @allure.story("添加多件商品")
    @allure.title("添加3件商品 - 购物车应有3件")
    @allure.severity(allure.severity_level.NORMAL)
    def test_add_multiple_items(self, driver):
        """添加3件→购物车验证数量=3"""
        self.products.add_products_to_cart(0, 1, 2)
        cart = self.products.go_to_cart()
        assert cart.get_item_count() == 3, "购物车应有3件商品"

    @allure.story("Continue Shopping")
    @allure.title("从购物车点击Continue Shopping应返回商品页")
    @allure.severity(allure.severity_level.NORMAL)
    def test_continue_shopping(self, driver):
        """购物车→Continue Shopping→确认回到商品页"""
        self.products.add_first_product()
        cart = self.products.go_to_cart()
        products_page = cart.continue_shopping()

        assert products_page.get_page_title() == "Products", "应返回商品页"
        assert products_page.get_product_count() > 0, "商品列表应正常显示"
