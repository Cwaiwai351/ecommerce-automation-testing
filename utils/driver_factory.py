"""WebDriver 工厂 — 统一管理浏览器驱动创建与销毁"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from config.config import BROWSER, HEADLESS, IMPLICIT_WAIT, WINDOW_SIZE
from utils.logger import log


def create_driver():
    """根据 config.py 配置创建对应浏览器 WebDriver 实例"""
    browser = BROWSER.lower()

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument(f"--window-size={WINDOW_SIZE}")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options
        )

    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if HEADLESS:
            options.add_argument("--headless")
        options.add_argument(f"--width={WINDOW_SIZE.split(',')[0]}")
        options.add_argument(f"--height={WINDOW_SIZE.split(',')[1]}")
        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=options
        )

    elif browser == "edge":
        options = webdriver.EdgeOptions()
        # 指定 Edge 浏览器路径（自动探测常见安装位置）
        import os as _os
        _edge_paths = [
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        ]
        for _p in _edge_paths:
            if _os.path.exists(_p):
                options.binary_location = _p
                break
        if HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument(f"--window-size={WINDOW_SIZE}")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        driver = webdriver.Edge(
            service=EdgeService(EdgeChromiumDriverManager().install()),
            options=options
        )

    else:
        raise ValueError(f"不支持的浏览器类型: {BROWSER}，可选 chrome / firefox / edge")

    driver.implicitly_wait(IMPLICIT_WAIT)
    log.info(f"✅ 浏览器已启动: {browser}, 无头模式={HEADLESS}")
    return driver


def quit_driver(driver):
    """安全退出 WebDriver"""
    if driver:
        try:
            driver.quit()
            log.info("🛑 浏览器已关闭")
        except Exception as e:
            log.warning(f"关闭浏览器时遇到异常: {e}")