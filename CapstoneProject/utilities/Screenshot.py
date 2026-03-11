import os
import pytest
from datetime import datetime

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()


    if report.when == "call" and report.failed:

        # Grab the WebDriver instance from the test that just failed
        driver = item.funcargs.get("driver", None)

        if driver:
            screenshot_dir = "screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)

            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            file_name = f"{item.name}_{timestamp}.png"

            file_path = os.path.join(screenshot_dir, file_name)

            driver.save_screenshot(file_path)
            print(f"\nScreenshot saved for failed test: {file_path}")