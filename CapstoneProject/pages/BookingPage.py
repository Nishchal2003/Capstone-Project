import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException

class Booking:
    Title = (By.XPATH, "//select[@x-model='primary_guest.title']")
    FirstName = (By.XPATH, "//input[@placeholder='Enter First Name']")
    LastName = (By.XPATH, "//input[@placeholder='Enter Last Name']")
    Email = (By.XPATH, "//input[@x-model='primary_guest.email']")
    country_code = (By.XPATH, "//select[@x-model='primary_guest.country_code']")
    Phone = (By.XPATH, "//input[@placeholder='Enter Phone Number']")
    Nationality = (By.XPATH, "//div[@class='mb-4']//select[@class='select']")

    Day = (By.XPATH,"//body[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[1]/select[1]")
    Month = (By.XPATH,"//body[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[1]/select[2]")
    Year = (By.XPATH,"//body[1]/div[2]/div[2]/div[1]/div[1]/form[1]/div[2]/div[2]/div[1]/div[3]/div[1]/div[1]/select[3]")
    ID = (By.XPATH, "//input[@placeholder='6 - 15 Numbers']")
    Payment = (By.XPATH, "//div[@class='font-semibold text-gray-900 text-base'][normalize-space()='Pay Later']")

    Agree = (By.XPATH, "//div[@class='checkbox-item']//div[@class='checkbox-custom']")
    ConfirmBooking = (By.XPATH, "//button[@type='submit']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def select_title(self, title_text):
        try:
            dropdown = self.wait.until(EC.element_to_be_clickable(self.Title))
            select_title = Select(dropdown)
            select_title.select_by_visible_text(title_text)
            assert select_title.first_selected_option.text == title_text, f"Expected Title '{title_text}' but got '{select_title.first_selected_option.text}'"
        except TimeoutException:
            print(f"Timeout: Could not find or click the Title dropdown.")
            raise
        except AssertionError as e:
            print(f"Verification failed: {e}")
            raise
        except Exception as e:
            print(f"An unexpected error occurred in select_title: {e}")
            raise

    def select_country_code(self, code):
        try:
            dropdown = self.wait.until(EC.element_to_be_clickable(self.country_code))
            select_country_code = Select(dropdown)
            select_country_code.select_by_visible_text(code)
            assert select_country_code.first_selected_option.text == code, "Country code selection failed"
        except TimeoutException:
            print(f"Timeout: Could not find or click the Country Code dropdown.")
            raise
        except Exception as e:
            print(f"Error in select_country_code: {e}")
            raise

    def select_nationality(self, nation):
        try:
            dropdown = self.wait.until(EC.element_to_be_clickable(self.Nationality))
            select_nationality = Select(dropdown)
            select_nationality.select_by_visible_text(nation)
            assert select_nationality.first_selected_option.text == nation, "Nationality selection failed"
        except TimeoutException:
            print(f"Timeout: Could not find or click the Nationality dropdown.")
            raise
        except Exception as e:
            print(f"Error in select_nationality: {e}")
            raise

    def DOB(self, day, month, year):
        try:
            dropdown_day = self.wait.until(EC.element_to_be_clickable(self.Day))
            select_day = Select(dropdown_day)
            select_day.select_by_visible_text(day)
            assert select_day.first_selected_option.text == day, "DOB Day selection failed"

            dropdown_month = self.wait.until(EC.element_to_be_clickable(self.Month))
            select_month = Select(dropdown_month)
            select_month.select_by_visible_text(month)
            assert select_month.first_selected_option.text == month, "DOB Month selection failed"

            dropdown_year = self.wait.until(EC.element_to_be_clickable(self.Year))
            select_year = Select(dropdown_year)
            select_year.select_by_visible_text(year)
            assert select_year.first_selected_option.text == year, "DOB Year selection failed"
        except TimeoutException:
            print("Timeout: One or more DOB dropdowns were not clickable.")
            raise
        except Exception as e:
            print(f"Error in DOB selection: {e}")
            raise

    def ID_Number(self, id_num):
        try:
            id_field = self.wait.until(EC.visibility_of_element_located(self.ID))
            id_field.clear()
            id_field.send_keys(id_num)
            assert id_field.get_attribute('value') == str(id_num), "ID Number input verification failed"
        except TimeoutException:
            print("Timeout: ID Number field is not visible.")
            raise
        except Exception as e:
            print(f"Error in ID_Number: {e}")
            raise

    def PaymentMethod(self):
        try:
            payment = self.wait.until(EC.element_to_be_clickable(self.Payment))
            assert payment.is_displayed(), "Payment method option is not visible on the page"
            actions = ActionChains(self.driver)
            actions.move_to_element(payment).click().perform()
            time.sleep(4)
            print("Pay later option is selected")
        except TimeoutException:
            print("Timeout: Payment method option was not clickable.")
            raise
        except Exception as e:
            print(f"Error in PaymentMethod: {e}")
            raise

    def confirm(self):
        try:
            accept_element = self.wait.until(EC.presence_of_element_located(self.Agree))
            actions = ActionChains(self.driver)
            actions.scroll_to_element(accept_element).perform()
            time.sleep(1)
            self.wait.until(EC.element_to_be_clickable(self.Agree))
            actions.move_to_element(accept_element).click().perform()
            time.sleep(3)
            assert accept_element.is_enabled(), "Agree checkbox/element is not enabled"
        except TimeoutException:
            print("Timeout: Could not locate or click the Agree checkbox.")
            raise
        except Exception as e:
            print(f"Error in confirm method: {e}")
            raise

    def Submit(self):
        try:
            confirmbooking = self.wait.until(EC.presence_of_element_located(self.ConfirmBooking))
            actions = ActionChains(self.driver)
            actions.scroll_to_element(confirmbooking).perform()
            time.sleep(1)
            self.wait.until(EC.element_to_be_clickable(self.ConfirmBooking))
            actions.move_to_element(confirmbooking).click().perform()
            time.sleep(3)
        except TimeoutException:
            print("Timeout: Confirm Booking button was not found or clickable.")
            raise
        except Exception as e:
            print(f"Error in Submit method: {e}")
            raise

    def fill_passenger_details(self, First_Name, Last_Name, Email_Adress, Phone_Number):
        try:
            first_name = self.wait.until(EC.visibility_of_element_located(self.FirstName))
            first_name.clear()
            first_name.send_keys(First_Name)
            assert first_name.get_attribute('value') == First_Name, "First Name input failed"

            last_name = self.wait.until(EC.visibility_of_element_located(self.LastName))
            last_name.clear()
            last_name.send_keys(Last_Name)
            assert last_name.get_attribute('value') == Last_Name, "Last Name input failed"

            email_field = self.wait.until(EC.visibility_of_element_located(self.Email))
            email_field.clear()
            email_field.send_keys(Email_Adress)
            assert email_field.get_attribute('value') == Email_Adress, "Email input failed"

            phone_field = self.wait.until(EC.visibility_of_element_located(self.Phone))
            phone_field.clear()
            phone_field.send_keys(Phone_Number)
            assert phone_field.get_attribute('value') == str(Phone_Number), "Phone Number input failed"
        except TimeoutException as e:
            print(f"Timeout: A passenger detail field was not visible. Details: {e}")
            raise
        except Exception as e:
            print(f"Error in fill_passenger_details: {e}")
            raise