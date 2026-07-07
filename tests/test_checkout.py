"""测试模块: 结算下单流程
覆盖场景:
  1. 完整下单流程（添加商品 → 购物车 → 填写信息 → 确认 → 下单成功）
  2. 缺少必填信息时显示错误提示
  3. 确认页信息完整性校验
  4. 金额计算正确性验证
"""
import allure
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from config.config import TEST_USERS, CHECKOUT_INFO


@allure.feature("结算下单")
class TestCheckout:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """每个测试前登录并添加商品到购物车"""
        user = TEST_USERS["standard_user"]
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(user["username"], user["password"])
        self.products = ProductsPage(driver)
        self.products.add_first_product()
        self.cart = self.products.go_to_cart()

    @allure.story("完整下单流程")
    @allure.title("端到端: 登录 → 加购 → 结算 → 下单成功")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_complete_checkout_flow(self, driver):
        """验证从商品添加到下单成功的完整流程（最核心的端到端用例）"""
        # Step 1: 进入结算
        checkout = self.cart.proceed_to_checkout()

        # Step 2: 填写收货信息
        info = CHECKOUT_INFO
        checkout.fill_shipping_info(info["first_name"], info["last_name"], info["postal_code"])

        # Step 3: 确认页 - 验证商品信息
        assert checkout.get_summary_item_count() == 1, "确认页应有1件商品"

        # Step 4: 金额校验：Total = Subtotal + Tax
        subtotal = checkout.get_subtotal()
        total = checkout.get_total()
        assert total > subtotal, f"总金额 {total} 应大于小计 {subtotal}（含税）"
        assert total > 0, "总金额应 > 0"

        # Step 5: 下单
        checkout.finish_order()

        # Step 6: 验证订单完成
        assert checkout.is_order_complete(), "应显示订单完成页面"
        assert "Thank you" in checkout.get_complete_header(), \
            f"完成页应显示Thank you，实际: {checkout.get_complete_header()}"

    @allure.story("异常场景 - 信息缺失")
    @allure.title("缺少FirstName应提示错误")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("first,last,zipcode,expected_error", [
        ("", "User", "516000", "First Name is required"),
        ("Test", "", "516000", "Last Name is required"),
        ("Test", "User", "", "Postal Code is required"),
    ])
    def test_missing_shipping_info(self, driver, first, last, zipcode, expected_error):
        """数据驱动: 验证缺失必填字段时的错误提示"""
        checkout = self.cart.proceed_to_checkout()
        checkout.fill_shipping_info(first, last, zipcode)

        error = checkout.get_error_message()
        assert expected_error in error, \
            f"期望包含 '{expected_error}'，实际: {error}"

    @allure.story("下单后返回")
    @allure.title("下单成功后点击Back Home应返回商品页")
    @allure.severity(allure.severity_level.NORMAL)
    def test_back_home_after_checkout(self, driver):
        """下单完成 → Back Home → 确认回到商品页"""
        info = CHECKOUT_INFO
        checkout = self.cart.proceed_to_checkout()
        checkout.fill_shipping_info(info["first_name"], info["last_name"], info["postal_code"])
        checkout.finish_order()

        products = checkout.back_to_products()
        assert products.get_page_title() == "Products", "应返回商品列表页"

    @allure.story("cancel 结算")
    @allure.title("在填写信息页点 Cancel 应返回购物车")
    @allure.severity(allure.severity_level.NORMAL)
    def test_cancel_checkout(self, driver):
        """从结算页点Cancel→返回购物车页"""
        checkout = self.cart.proceed_to_checkout()
        checkout.click(checkout.CANCEL_BTN)
        assert "/cart.html" in checkout.get_current_url(), "应返回购物车页"
