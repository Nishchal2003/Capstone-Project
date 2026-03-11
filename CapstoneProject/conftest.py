import pytest
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()

    custom_download_dir = r"E:\Nishchal\CapstoneProject\Invoice"

    os.makedirs(custom_download_dir, exist_ok=True)

    prefs = {
        "download.default_directory": custom_download_dir,
        "download.prompt_for_download": False,
        "directory_upgrade": True,
        "plugins.always_open_pdf_externally": True
    }
    chrome_options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )

    driver.maximize_window()
    driver.get("https://phptravels.net/flights")

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()


    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver", None)

        if driver:
            screenshot_dir = "screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)

            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            file_name = f"screenshot_{timestamp}.png"

            file_path = os.path.join(screenshot_dir, file_name)

            driver.save_screenshot(file_path)
            print(f"\nScreenshot saved for failed test: {file_path}")