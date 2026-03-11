import time
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException


class InvoicePage:
    Download = (By.XPATH, "//div[@class='btn light w-full flex items-center justify-start gap-2 cursor-pointer']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def download_invoice_page(self):
        try:
            download = self.wait.until(EC.presence_of_element_located(self.Download))
            assert download is not None, "Download button element was not found in the DOM"

            actions = ActionChains(self.driver)
            actions.scroll_to_element(download).perform()
            time.sleep(2)

            self.wait.until(EC.element_to_be_clickable(self.Download))
            assert download.is_displayed(), "Download button is present but not visible on screen"
            actions.move_to_element(download).click().perform()

            time.sleep(5)

            DOWNLOAD_DIR = r"E:\Nishchal\CapstoneProject\Invoice"

            assert os.path.exists(DOWNLOAD_DIR), f"The directory path does not exist: {DOWNLOAD_DIR}"

            all_files = os.listdir(DOWNLOAD_DIR)
            downloaded_files = [f for f in all_files if f.startswith("flight_invoice_") and f.endswith(".pdf")]

            assert len(downloaded_files) > 0, f"Download failed! No flight_invoice PDF found in {DOWNLOAD_DIR}"

            full_file_path = os.path.join(DOWNLOAD_DIR, downloaded_files[0])
            print(f"Success! Downloaded file: {full_file_path}")

        except TimeoutException:
            print("Timeout Error: The download button took too long to appear or become clickable.")
            raise
        except AssertionError as e:
            print(f"Assertion Error: {e}")
            raise
        except Exception as e:
            print(f"An unexpected error occurred during the download process: {e}")
            raise