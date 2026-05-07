from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from utils.elements import get_clickable_element

def login(wait: WebDriverWait, password: str):
    """
    Realiza login na interface da ONT.

    :param wait: Instância do WebDriverWait.
    :param password: Senha da ONT.
    """
    password_input = wait.until(
        EC.visibility_of_element_located(
            (By.ID, 'pc-login-password')
        )
    )

    password_input.send_keys(password)
    password_input.send_keys(Keys.ENTER)

    try:
        get_clickable_element(
            wait,
            By.ID,
            'confirm-yes'
        ).click()
    except TimeoutException:
        pass
