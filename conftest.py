"""项目根目录 conftest — pytest 全局夹具"""
import os
import sys
import pytest
import allure
from datetime import datetime

# 把项目根目录加到 sys.path
sys.path.insert(0, os.path.dirname(__file__))

from utils.driver_factory import create_driver, quit_driver
from config.config import SCREENSHOT_ON_FAILURE, SCREENSHOT_DIR


@pytest.fixture(scope="function")
def driver():
    """
    每个测试用例共享的 WebDriver 实例。
    scope="function" 保证每条用例都从干净浏览器状态开始。
    """
    drv = create_driver()
    yield drv
    quit_driver(drv)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    pytest 钩子：当测试失败时自动截图，并附加到 Allure 报告。
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver", None)
        if driver and SCREENSHOT_ON_FAILURE:
            os.makedirs(SCREENSHOT_DIR, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{item.name}_{timestamp}.png"
            filepath = os.path.join(SCREENSHOT_DIR, filename)
            driver.save_screenshot(filepath)
            # 附加到 Allure 报告
            with open(filepath, "rb") as f:
                allure.attach(
                    f.read(),
                    name=f"失败截图 - {item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
