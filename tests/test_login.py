"""测试模块: 登录功能
覆盖场景:
  1. 标准用户正常登录
  2. 被锁定用户登录（预期失败）
  3. 错误密码登录（预期失败）
  4. 空用户名/密码登录（预期失败）
  5. 登录后登出
"""
import allure
import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from config.config import TEST_USERS


@allure.feature("登录功能")
class TestLogin:

    @allure.story("正常登录流程")
    @allure.title("标准用户登录 - 应成功跳转到商品页")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_standard_user_login_success(self, driver):
        """验证标准用户能正常登录并跳转到商品列表页"""
        user = TEST_USERS["standard_user"]
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(user["username"], user["password"])

        assert login_page.is_login_success(), "登录成功后应跳转到 /inventory.html"
        products_page = ProductsPage(driver)
        assert products_page.get_page_title() == "Products", "商品页标题应为 Products"

    @allure.story("异常登录 - 被锁定用户")
    @allure.title("被锁定用户登录 - 应显示错误提示并停留在登录页")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_locked_out_user_login_fails(self, driver):
        """验证锁定用户登录时系统正确拒绝"""
        user = TEST_USERS["locked_out_user"]
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(user["username"], user["password"])

        assert login_page.is_login_page(), "锁定用户应停留在登录页"
        error = login_page.get_error_message()
        assert "locked out" in error.lower(), f"错误提示应包含 'locked out'，实际: {error}"

    @allure.story("异常登录 - 错误密码")
    @allure.title("错误密码登录 - 应显示错误提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_wrong_password_login_fails(self, driver):
        """使用正确用户名+错误密码登录，验证系统拒绝"""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "wrong_password")

        assert login_page.is_login_page(), "错误密码应停留在登录页"
        error = login_page.get_error_message()
        assert "Username and password do not match" in error

    @allure.story("异常登录 - 空输入")
    @allure.title("空用户名登录 - 应提示用户名为必填")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("username,password,expected_error", [
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
        ("", "", "Username is required"),
    ])
    def test_empty_credentials_login_fails(self, driver, username, password, expected_error):
        """数据驱动: 验证空用户名/密码时的错误提示"""
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(username, password)

        assert login_page.is_login_page()
        error = login_page.get_error_message()
        assert expected_error in error, f"期望包含 '{expected_error}'，实际: {error}"

    @allure.story("登出功能")
    @allure.title("登录后登出 - 应返回登录页")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_logout(self, driver):
        """登录 → 登出 → 确认回到登录页"""
        user = TEST_USERS["standard_user"]
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login(user["username"], user["password"])

        # 登出
        products_page = ProductsPage(driver)
        products_page.logout()

        assert LoginPage(driver).is_login_page(), "登出后应回到登录页"
