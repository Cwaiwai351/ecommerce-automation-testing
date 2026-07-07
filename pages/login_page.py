"""LoginPage — 登录页"""
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import BASE_URL


class LoginPage(BasePage):
    """SauceDemo 登录页面"""

    # --- 页面元素定位器 ---
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON   = (By.ID, "login-button")
    ERROR_MESSAGE  = (By.CSS_SELECTOR, "[data-test='error']")

    # --- 页面操作 ---

    @allure.step("打开登录页面")
    def open(self):
        super().open(BASE_URL)
        return self

    @allure.step("执行登录: 用户名='{username}'")
    def login(self, username: str, password: str):
        """填写用户名、密码并点击登录按钮"""
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        return self

    @allure.step("获取登录错误提示")
    def get_error_message(self) -> str:
        """获取登录失败时的错误信息文本"""
        return self.get_text(self.ERROR_MESSAGE)

    @allure.step("检查是否仍在登录页")
    def is_login_page(self) -> bool:
        """判断是否仍在登录页（登录失败时会停留）"""
        return self.is_displayed(self.LOGIN_BUTTON)

    @allure.step("检查是否登录成功（已跳转到商品页）")
    def is_login_success(self) -> bool:
        """登录成功后 URL 会变为 /inventory.html"""
        return "/inventory.html" in self.get_current_url()
