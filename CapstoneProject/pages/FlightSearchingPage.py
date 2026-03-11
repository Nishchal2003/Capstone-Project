from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException

class FlightSearchPage:
    LoadingOverlay = (By.ID, "page-loader")
    Departure = (By.XPATH, "//input[@placeholder='Departure City or Airport']")
    Arival = (By.ID, "arrival_airport_input")
    StartingDate = (By.XPATH, "//body[1]/div[3]/div[1]/table[1]/tbody[1]/tr[4]/td[2]/div[1]")
    SearchButton = (By.XPATH, "//span[normalize-space()='Search Flights']")
    BookNow = (By.XPATH, "//button[contains(., 'Book Now')]")

    OneWayDropDown = (By.XPATH, "//span[normalize-space()='One Way']")
    RoundTripDropDown = (By.XPATH, "//span[@x-text='getSelectedName()']/parent::div")

    CityOptions = "//*[contains(text(),'{0}')]"
    FlightType = "//*[normalize-space()='{0}']"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def wait_for_page_to_load(self):
        try:
            is_invisible = self.wait.until(EC.invisibility_of_element_located(self.LoadingOverlay))
            assert is_invisible, "Loading overlay did not disappear in the allocated time."
        except TimeoutException:
            print("Timeout: Page loader overlay is still blocking the page.")
            raise
        except Exception as e:
            print(f"Error waiting for page to load: {e}")
            raise

    def _select_city_from_dropdown(self, input_locator, city_name):
        try:
            input_element = self.wait.until(EC.element_to_be_clickable(input_locator))
            assert input_element.is_displayed(), f"Input element for {city_name} is not displayed."

            input_element.click()
            input_element.clear()
            input_element.send_keys(city_name)

            assert input_element.get_attribute('value') == city_name, f"Failed to input '{city_name}' into the field."

            dynamic_xpath = self.CityOptions.format(city_name)
            option = self.wait.until(EC.element_to_be_clickable((By.XPATH, dynamic_xpath)))
            option.click()
        except TimeoutException:
            print(f"Timeout: Could not find or interact with the dropdown for city '{city_name}'.")
            raise
        except AssertionError as e:
            print(f"Assertion Error in city selection: {e}")
            raise
        except Exception as e:
            print(f"Unexpected error in _select_city_from_dropdown: {e}")
            raise

    def enter_departure_city(self, city_name):
        self._select_city_from_dropdown(self.Departure, city_name)

    def enter_arrival_city(self, city_name):
        self._select_city_from_dropdown(self.Arival, city_name)

    def select_date(self):
        try:
            date_element = self.wait.until(EC.element_to_be_clickable(self.StartingDate))
            assert date_element.is_displayed(), "Starting date element is not visible."
            date_element.click()
        except TimeoutException:
            print("Timeout: Starting date element was not clickable.")
            raise
        except Exception as e:
            print(f"Error in select_date: {e}")
            raise

    def Flight_Type(self, flight_type):
        try:
            if flight_type == "One Way":
                dropdown_trigger = self.wait.until(EC.element_to_be_clickable(self.OneWayDropDown))
            else:
                dropdown_trigger = self.wait.until(EC.element_to_be_clickable(self.RoundTripDropDown))

            assert dropdown_trigger.is_displayed(), f"Dropdown trigger for flight type '{flight_type}' is hidden."
            dropdown_trigger.click()

            dynamic_xpath = self.FlightType.format(flight_type)
            option_to_select = self.wait.until(EC.element_to_be_clickable((By.XPATH, dynamic_xpath)))
            option_to_select.click()
        except TimeoutException:
            print(f"Timeout: Could not select flight type '{flight_type}'.")
            raise
        except AssertionError as e:
            print(f"Assertion Error: {e}")
            raise
        except Exception as e:
            print(f"Error in Flight_Type: {e}")
            raise

    def click_search(self):
        try:
            search_btn = self.wait.until(EC.element_to_be_clickable(self.SearchButton))
            assert search_btn.is_enabled(), "Search button is present but disabled."
            search_btn.click()
        except TimeoutException:
            print("Timeout: Search button was not found or not clickable.")
            raise
        except Exception as e:
            print(f"Error in click_search: {e}")
            raise

    def click_first_book_now(self):
        try:
            buttons = self.wait.until(EC.presence_of_all_elements_located(self.BookNow))
            assert len(buttons) > 0, "No 'Book Now' buttons were found on the search results page."

            assert buttons[0].is_enabled(), "The first 'Book Now' button is disabled."
            self.driver.execute_script("arguments[0].click();", buttons[0])
        except TimeoutException:
            print("Timeout: Timed out waiting for 'Book Now' buttons to load.")
            raise
        except AssertionError as ae:
            print(f"Assertion Error: {ae}")
            raise
        except Exception as e:
            print(f"Error clicking the first 'Book Now' button: {e}")
            raise