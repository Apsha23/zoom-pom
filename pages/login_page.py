# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# class HomePage:
#     def __init__(self, driver):
#         self.driver = driver
#     mail_xpath = "//input[@id='email']"
#     next_button_xpath = "//span[text()=' Next ']"
#     password_id = "password"
#     signin_xpath = "//span[normalize-space()='Sign in']"
#
#     def login_page(self, email, password):
#
#         WebDriverWait(self.driver, 10).until(
#             EC.element_to_be_clickable((By.XPATH, self.mail_xpath))
#         ).send_keys(email)
#
#         WebDriverWait(self.driver, 10).until(
#             EC.element_to_be_clickable((By.XPATH, self.next_button_xpath))
#         ).click()
#
#         WebDriverWait(self.driver, 10).until(
#             EC.element_to_be_clickable((By.ID, self.password_id))
#         ).send_keys(password)
#
#         WebDriverWait(self.driver, 10).until(
#             EC.element_to_be_clickable((By.XPATH, self.signin_xpath))
#         ).click()





from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:
    def __init__(self, driver):
        self.driver = driver

    mail_xpath = "//input[@id='email']"
    next_button_xpath = "//span[text()=' Next ']"
    password_id = "password"
    signin_xpath = "//span[normalize-space()='Sign in']"

    def login_page(self, email, password):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.mail_xpath))
        ).send_keys(email)

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.next_button_xpath))
        ).click()

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, self.password_id))
        ).send_keys(password)

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, self.signin_xpath))
        ).click()
