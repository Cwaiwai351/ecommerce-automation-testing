# 🛒 电商平台 Web 自动化测试实践

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Selenium](https://img.shields.io/badge/Selenium-4.15+-green.svg)](https://www.selenium.dev/)
[![Pytest](https://img.shields.io/badge/Pytest-7.4+-orange.svg)](https://docs.pytest.org/)
[![Allure](https://img.shields.io/badge/Allure-2.13+-yellow.svg)](https://docs.qameta.io/allure/)

基于 **Python + Selenium + Pytest + Allure** 的 Web 自动化测试框架，采用 **Page Object Model** 设计模式，以 [SauceDemo](https://www.saucedemo.com) 为测试目标站点，覆盖电商核心业务流程。

> 🎯 该项目为软件测试实习求职项目，展示自动化测试工程化能力。

---

## 📁 项目结构

```
ecommerce-automation-testing/
│
├── config/                     # 全局配置
│   └── config.py               # URL、超时、用户凭证、浏览器设置
│
├── pages/                      # Page Object 页面层
│   ├── base_page.py            # 页面基类（封装等待、查找、点击等通用操作）
│   ├── login_page.py           # 登录页
│   ├── products_page.py        # 商品列表页
│   ├── cart_page.py            # 购物车页
│   └── checkout_page.py        # 结算页（填写信息 → 确认 → 完成）
│
├── tests/                      # 测试用例
│   ├── test_login.py           # 登录功能测试（5条）
│   ├── test_products.py        # 商品浏览与排序测试（5条）
│   ├── test_cart.py            # 购物车功能测试（4条）
│   └── test_checkout.py        # 结算下单流程测试（4条）
│
├── utils/                      # 工具层
│   ├── driver_factory.py       # WebDriver 工厂（自动管理驱动版本）
│   └── logger.py               # 统一日志
│
├── test_data/                  # 测试数据（可扩展）
├── reports/                    # 测试报告输出
├── allure-results/             # Allure 原始数据
├── screenshots/                # 失败自动截图
│
├── conftest.py                 # pytest 全局夹具 & 失败截图钩子
├── pytest.ini                  # pytest 配置
├── requirements.txt            # Python 依赖
├── .gitignore
└── README.md
```

---

## 🚀 快速开始

### 1. 环境要求

- Python 3.9+
- Chrome 浏览器（自动匹配驱动版本，无需手动下载 chromedriver）

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行测试

```bash
# 运行全部测试
pytest

# 运行指定模块
pytest tests/test_login.py

# 运行冒烟测试
pytest -m smoke

# 并发运行（2个进程）
pytest -n 2

# 无头模式（后台运行，不弹出浏览器）
# 编辑 config/config.py，设置 HEADLESS = True
```

### 4. 查看报告

```bash
# HTML 报告（自动生成在 reports/ 目录）
open reports/test-report.html

# Allure 报告（需安装 allure 命令行工具）
allure serve allure-results
```

---

## 🧪 测试覆盖范围

| 模块 | 用例数 | 覆盖场景 |
|---|---|---|
| **登录功能** | 5 | 正常登录、锁定用户、错误密码、空输入（数据驱动×3）、登出 |
| **商品浏览** | 5 | 列表加载、价格升序、价格降序、名称降序、角标更新 |
| **购物车** | 4 | 加购验证、移除商品、多件加购、Continue Shopping |
| **结算下单** | 4 | 完整E2E流程、缺失信息（数据驱动×3）、BackHome、取消结算 |

> **共 18 条测试用例**，覆盖正向流程 + 异常边界 + 数据驱动测试。

---

## 🏗️ 设计特点

### Page Object Model（POM）
- 页面元素与业务操作分离，一个页面一个类
- 页面跳转方法返回目标页面对象，支持链式调用
- 基类封装通用操作（显式等待、截图、日志），子类零重复代码

### 数据驱动测试
- `@pytest.mark.parametrize` 实现同一用例多组数据
- 用户凭证集中管理于 `config.py`，易于维护

### 失败自动截图
- 通过 `conftest.py` 中的 `pytest_runtest_makereport` 钩子实现
- 失败截图自动附加到 Allure 报告，加速缺陷定位

### 浏览器驱动自动管理
- 使用 `webdriver-manager` 自动下载匹配的 ChromeDriver
- 无需手动管理驱动版本

---

## 📊 报告预览

Allure 报告包含：
- 用例通过率 / 失败详情
- 每个步骤的执行日志（`@allure.step`）
- 失败自动截图
- 按 Feature / Story 分类的测试概览

---

## 📝 后续扩展计划

- [ ] 接入 Jenkins / GitHub Actions 实现 CI 持续集成
- [ ] 增加更多边界测试场景（网络超时、元素不存在等）
- [ ] 支持多浏览器并行测试（Chrome + Firefox + Edge）
- [ ] 对接真实电商网站

---

## 👤 关于作者

陈乙雄 | 广东理工学院 人工智能本科 2023级  
求职意向：软件测试实习生  
邮箱：1309752508@qq.com
