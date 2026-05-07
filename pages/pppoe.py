import time

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait

from settings import DEFAULT_SLEEP

from utils.elements import (
    get_clickable_element,
    get_element_value
)

def collect_pppoe_info(
    wait: WebDriverWait,
    driver: WebDriver
):
    """
    Coleta informações PPPoE.
    """
    get_clickable_element(
        wait,
        By.XPATH,
        "//a[@url='wan.htm']"
    ).click()

    get_clickable_element(
        wait,
        By.XPATH,
        "//a[.//span[text()='Internet']]"
    ).click()

    get_clickable_element(
        wait,
        By.CSS_SELECTOR,
        "span.edit-modify-icon[data-index='1']"
    ).click()

    time.sleep(DEFAULT_SLEEP)

    driver.execute_script(
        """
        document
            .getElementsByClassName('advanced-block')[0]
            .scrollIntoView()
        """
    )

    get_clickable_element(
        wait,
        By.ID,
        'pppoeClick'
    ).click()

    return {
        'pppoe': {
            'login': get_element_value(wait, 'username'),
            'mtu': get_element_value(wait, 'pppmtu')
        }
    }
