"""全局配置文件"""
import os

# --- 目标网站 ---
BASE_URL = "https://www.saucedemo.com"

# --- 超时设置 (秒) ---
IMPLICIT_WAIT = 10
EXPLICIT_WAIT = 15

# --- 浏览器设置 ---
BROWSER = "edge"            # chrome | firefox | edge（本机无Chrome，使用Edge）
HEADLESS = True             # True = 无头模式（CI环境用），本机测试改为False可看效果
WINDOW_SIZE = "1920,1080"

# --- 截图设置 ---
SCREENSHOT_ON_FAILURE = True
SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "screenshots")

# --- 测试用户凭证 (SauceDemo 标准用户) ---
# 来源: https://www.saucedemo.com 页面展示的用户列表
TEST_USERS = {
    "standard_user": {
        "username": "standard_user",
        "password": "secret_sauce",
        "description": "标准用户，可正常使用所有功能"
    },
    "locked_out_user": {
        "username": "locked_out_user",
        "password": "secret_sauce",
        "description": "被锁定的用户，登录会失败"
    },
    "problem_user": {
        "username": "problem_user",
        "password": "secret_sauce",
        "description": "问题用户，商品图片可能加载异常"
    },
    "performance_glitch_user": {
        "username": "performance_glitch_user",
        "password": "secret_sauce",
        "description": "性能故障用户，页面加载较慢"
    },
}

# --- 用户信息（结算用）---
CHECKOUT_INFO = {
    "first_name": "Test",
    "last_name": "User",
    "postal_code": "516000"
}

# --- 项目根目录 ---
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
